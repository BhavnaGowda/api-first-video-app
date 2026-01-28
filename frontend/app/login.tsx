import { View, Text, TextInput, Button } from "react-native";
import { useState } from "react";
import { useRouter } from "expo-router";
import api from "@/src/api/client";
import { saveToken } from "@/src/storage/auth";





export default function Login() {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const onLogin = async () => {
    const res = await api.post("/auth/login", { email, password });
    await saveToken(res.data.access_token);
    router.replace("/dashboard");
  };

  return (
    <View style={{ padding: 24 }}>
      <Text>Login</Text>

      <TextInput
        placeholder="Email"
        value={email}
        onChangeText={setEmail}
        autoCapitalize="none"
      />

      <TextInput
        placeholder="Password"
        value={password}
        onChangeText={setPassword}
        secureTextEntry
      />

      <Button title="Login" onPress={onLogin} />
      <Button title="Go to Signup" onPress={() => router.push("/signup")} />
    </View>
  );
}
