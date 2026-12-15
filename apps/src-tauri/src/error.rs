use serde::{Serialize, Serializer, ser::SerializeStruct};

/// Kiểu lỗi chung của vỏ Tauri. Sang frontend thành `{ kind, message }`.
#[derive(Debug, thiserror::Error)]
pub enum Error {
    #[error(transparent)]
    Tauri(#[from] tauri::Error),
}

impl Error {
    fn kind(&self) -> &'static str {
        match self {
            Error::Tauri(_) => "tauri",
        }
    }
}

impl Serialize for Error {
    fn serialize<S: Serializer>(&self, serializer: S) -> std::result::Result<S::Ok, S::Error> {
        let mut s = serializer.serialize_struct("Error", 2)?;
        s.serialize_field("kind", self.kind())?;
        s.serialize_field("message", &self.to_string())?;
        s.end()
    }
}

pub type Result<T> = std::result::Result<T, Error>;

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn serializes_kind_and_message() {
        let err = Error::Tauri(tauri::Error::WindowNotFound);
        let json = serde_json::to_value(&err).unwrap();
        assert_eq!(json["kind"], "tauri");
        assert_eq!(json["message"], err.to_string());
    }
}
