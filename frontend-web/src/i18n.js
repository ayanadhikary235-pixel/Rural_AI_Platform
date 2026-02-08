import i18n from "i18next";

i18n.init({
  lng: "bn",
  resources: {
    bn: { translation: { hello: "নমস্কার" }},
    hi: { translation: { hello: "नमस्ते" }},
    en: { translation: { hello: "Hello" }}
  }
});

export default i18n;
