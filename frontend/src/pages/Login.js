import React, { useState, useEffect } from 'react';
import { botAPI } from '../api';
import {
  isPlatformAuthenticatorAvailable, createCredential, getCredential,
  deviceLabel, describeWebAuthnError,
} from '../webauthnClient';
import ChangePasswordForm from '../components/ChangePasswordForm';
import PasswordInput from '../components/PasswordInput';
import ForgotPasswordForm from '../components/ForgotPasswordForm';

const panel = {
  background: 'linear-gradient(160deg, #132238 0%, #0e1828 60%, #0b1422 100%)', border: '1px solid #1e2e44', borderRadius: '16px',
  padding: '16px', marginBottom: '16px', color: '#f3f6fb', boxShadow: '0 8px 24px -12px rgba(16,185,129,0.28)',
};
// SuperBot EVX (restyling 30/11/2026): solo grafica, flussi di accesso invariati
const PRIMARY = 'linear-gradient(135deg, #10b981 0%, #2dd4bf 60%, #f5c451 140%)';

// "Password errata" solo se il server risponde davvero 401: prima qualunque
// errore (server irraggiungibile, richiesta bloccata dal browser, 5xx) veniva
// mostrato come password sbagliata, nascondendo il problema vero.
const loginErrorMessage = (e) => {
  const status = e?.response?.status;
  const detail = e?.response?.data?.detail;
  if (status === 401) return 'Password errata';
  if ((status === 429 || status === 503) && typeof detail === 'string') return detail;
  if (!e?.response) return 'Impossibile contattare il server. Controlla la connessione e riprova.';
  return `Errore del server (${status}). Riprova tra poco.`;
};

// Fasi: 'login' -> (eventuale) 'change' -> (eventuale) 'bio' -> app
export default function Login({ onLogin }) {
  const [stage, setStage] = useState('login');
  const [pwd, setPwd] = useState('');
  const [error, setError] = useState('');
  const [info, setInfo] = useState('');
  const [loading, setLoading] = useState(false);
  const [bioAvailable, setBioAvailable] = useState(false);
  // { token, reason: 'first_login'|'expired', knownOld, askOld }
  const [change, setChange] = useState(null);

  useEffect(() => {
    (async () => {
      try {
        const [{ data: status }, platformOk] = await Promise.all([
          botAPI.webauthnStatus(),
          isPlatformAuthenticatorAvailable(),
        ]);
        setBioAvailable(!!status.available && platformOk);
      } catch {
        setBioAvailable(false);
      }
    })();
  }, []);

  // Sessione completa ottenuta: salva il token e, se ha senso, propone
  // l'impronta prima di entrare nell'app.
  const finishLogin = async (token, { offerBio } = {}) => {
    sessionStorage.setItem('sb_token', token);
    if (offerBio) {
      try {
        const [{ data: status }, platformOk] = await Promise.all([
          botAPI.webauthnStatus(), isPlatformAuthenticatorAvailable(),
        ]);
        if (platformOk && !status.has_credentials) {
          setStage('bio');
          return;
        }
      } catch { /* non blocca l'accesso */ }
    }
    onLogin();
  };

  // Risposta di login/biometrico: token completo oppure token limitato +
  // must_change ('first_login' | 'expired').
  const handleLoginResponse = (data, typedPassword) => {
    if (data.must_change) {
      setChange({
        token: data.token,
        reason: data.must_change,
        knownOld: typedPassword || '',
        askOld: !typedPassword,
      });
      setStage('change');
      return Promise.resolve();
    }
    return finishLogin(data.token, { offerBio: true });
  };

  const handleLogin = async () => {
    if (!pwd) return;
    setLoading(true); setError(''); setInfo('');
    try {
      const { data } = await botAPI.login(pwd);
      await handleLoginResponse(data, pwd);
    } catch (e) {
      setError(loginErrorMessage(e));
    } finally {
      setLoading(false);
    }
  };

  const handleBioLogin = async () => {
    setLoading(true); setError(''); setInfo('');
    try {
      const { data: options } = await botAPI.webauthnLoginOptions();
      const { state_id, credentialJSON } = await getCredential(options);
      const { data } = await botAPI.webauthnLoginVerify(state_id, credentialJSON);
      await handleLoginResponse(data, '');
    } catch {
      setError('Accesso biometrico non riuscito, usa la password');
    } finally {
      setLoading(false);
    }
  };

  const handleRegisterBio = async () => {
    setLoading(true); setError('');
    try {
      const { data: options } = await botAPI.webauthnRegisterOptions();
      const { state_id, credentialJSON } = await createCredential(options);
      await botAPI.webauthnRegisterVerify(state_id, credentialJSON, deviceLabel());
      onLogin();
    } catch (e) {
      // Mostra il motivo vero (e il codice tecnico), non un generico "non disponibile".
      console.warn('Attivazione impronta fallita:', e);
      setError(`Impronta non attivata. ${describeWebAuthnError(e)} Puoi riprovare più tardi da Impostazioni.`);
      setLoading(false);
    }
  };

  const reasonText = change?.reason === 'expired'
    ? 'La password è scaduta (dura 60 giorni). Scegline una nuova per continuare.'
    : 'Primo accesso: scegli la tua password personale. Quella iniziale non servirà più.';

  return (
    <div style={{
      minHeight: '100vh', display: 'flex', flexDirection: 'column',
      alignItems: 'center', justifyContent: 'center', padding: '24px',
      background: 'radial-gradient(80% 45% at 50% 22%, rgba(16,185,129,0.18) 0%, rgba(16,185,129,0) 70%), #050a14'
    }}>
      <img src={`${process.env.PUBLIC_URL || ''}/brand/superbot-evx-logo.webp`} alt="" width="168" height="168"
        style={{ width: 168, height: 168, borderRadius: 32, marginBottom: 14,
          boxShadow: '0 0 48px -8px rgba(52,211,160,0.45), 0 0 0 1px rgba(245,196,81,0.18)' }} />
      <h1 style={{
        fontSize: '28px', fontWeight: 800, marginBottom: '6px', letterSpacing: '-0.01em',
        background: 'linear-gradient(90deg, #f3f6fb 0%, #34d3a0 55%, #f5c451 100%)',
        WebkitBackgroundClip: 'text', backgroundClip: 'text', color: 'transparent'
      }}>SuperBot EVX</h1>
      <p style={{ color: '#9db0c6', marginBottom: '28px', fontSize: '14px' }}>Evolution X Fusion · solo PAPER</p>
      <div style={{ width: '100%', maxWidth: '360px' }}>

        {stage === 'change' && change && (
          <div style={panel}>
            <p style={{ marginBottom: '14px', fontSize: '14px', lineHeight: 1.4 }}>{reasonText}</p>
            <ChangePasswordForm
              askOld={change.askOld}
              knownOld={change.knownOld}
              token={change.token}
              onSuccess={(newToken) => finishLogin(newToken, { offerBio: true })}
            />
          </div>
        )}

        {stage === 'forgot' && (
          <div style={panel}>
            <h2 style={{ fontSize: '16px', margin: '0 0 12px' }}>Password dimenticata</h2>
            <ForgotPasswordForm
              onSuccess={(newToken) => finishLogin(newToken, { offerBio: true })}
              onCancel={() => setStage('login')}
            />
          </div>
        )}

        {stage === 'bio' && (
          <div style={panel}>
            <p style={{ marginBottom: '12px', fontSize: '14px' }}>
              Vuoi attivare l'accesso con impronta digitale su questo dispositivo, così non devi sempre digitare la password?
            </p>
            {error && <p style={{ color: '#f87171', fontSize: '13px', marginBottom: '10px' }}>{error}</p>}
            <div style={{ display: 'flex', gap: '8px' }}>
              <button onClick={handleRegisterBio} disabled={loading} style={{
                flex: 1, padding: '10px', borderRadius: '12px', background: PRIMARY,
                color: '#04130e', border: 'none', fontWeight: 'bold', cursor: 'pointer'
              }}>{loading ? '...' : 'Attiva impronta'}</button>
              <button onClick={onLogin} disabled={loading} style={{
                flex: 1, padding: '10px', borderRadius: '10px', background: 'none',
                color: '#9db0c6', border: '1px solid #1e2e44', cursor: 'pointer'
              }}>Più tardi</button>
            </div>
          </div>
        )}

        {stage === 'login' && (
          <>
            {bioAvailable && (
              <button onClick={handleBioLogin} disabled={loading} style={{
                width: '100%', padding: '14px', borderRadius: '12px', marginBottom: '16px',
                background: '#0e1828', border: '1px solid #2dd4bf', color: '#5eead4',
                fontSize: '15px', fontWeight: 'bold', cursor: loading ? 'not-allowed' : 'pointer',
                display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '8px'
              }}>
                👆 Sblocca con impronta digitale
              </button>
            )}

            <PasswordInput
              placeholder="Password"
              autoComplete="current-password"
              value={pwd}
              onChange={e => setPwd(e.target.value)}
              onKeyDown={e => e.key === 'Enter' && handleLogin()}
              style={{
                width: '100%', padding: '14px 16px', borderRadius: '12px', boxSizing: 'border-box',
                border: '1px solid #1e2e44', background: '#0a1220',
                color: '#f3f6fb', fontSize: '16px', marginBottom: '12px', outline: 'none'
              }}
            />
            {error && <p style={{ color: '#f87171', marginBottom: '12px', textAlign: 'center' }}>{error}</p>}
            {info && <p style={{ color: '#4ade80', marginBottom: '12px', textAlign: 'center' }}>{info}</p>}
            <button onClick={handleLogin} disabled={loading} style={{
              width: '100%', padding: '14px', borderRadius: '12px',
              background: loading ? '#1e2e44' : PRIMARY, boxShadow: loading ? 'none' : '0 8px 22px -10px rgba(16,185,129,0.6)',
              color: loading ? '#cdd6e3' : '#04130e', fontSize: '16px', fontWeight: 800, minHeight: 50,
              border: 'none', cursor: loading ? 'not-allowed' : 'pointer'
            }}>
              {loading ? 'Accesso...' : 'Accedi'}
            </button>
            <button type="button" onClick={() => { setError(''); setInfo(''); setStage('forgot'); }}
              disabled={loading} style={{
                width: '100%', marginTop: '14px', background: 'none', border: 'none',
                color: '#5eead4', fontSize: '14px', cursor: 'pointer', padding: '8px'
              }}>
              Password dimenticata?
            </button>
          </>
        )}
      </div>
    </div>
  );
}
