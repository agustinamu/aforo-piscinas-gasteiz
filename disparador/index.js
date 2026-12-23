// Lanza el workflow recolectar.yml, porque el horario propio de GitHub no salta.
const URL_LANZAR =
  "https://api.github.com/repos/agustinamu/aforo-piscinas-gasteiz/actions/workflows/recolectar.yml/dispatches";

export default {
  async scheduled(_evento, env) {
    const respuesta = await fetch(URL_LANZAR, {
      method: "POST",
      headers: {
        Authorization: `Bearer ${env.GITHUB_TOKEN}`,
        Accept: "application/vnd.github+json",
        "User-Agent": "disparador-aforo",
        "X-GitHub-Api-Version": "2022-11-28",
      },
      body: JSON.stringify({ ref: "main" }),
    });
    if (!respuesta.ok) {
      throw new Error(`GitHub respondió ${respuesta.status}: ${await respuesta.text()}`);
    }
  },
};
