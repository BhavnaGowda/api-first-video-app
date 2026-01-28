import { View, Text, TextInput, Button } from "react-native";
import { useState } from "react";
import { useRouter } from "expo-router";
import api from "../src/api/client";




export default function Signup() {
  const router = useRouter();
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const onSignup = async () => {
    await api.post("/auth/signup", { name, email, password });
    router.replace("/login");
  };

  return (
    <View style={{ padding: 24 }}>
      <Text>Signup</Text>

      <TextInput placeholder="Name" value={name} onChangeText={setName} />
      <TextInput placeholder="Email" value={email} onChangeText={setEmail} />
      <TextInput placeholder="Password" secureTextEntry value={password} onChangeText={setPassword} />

      <Button title="Create Account" onPress={onSignup} />
    </View>
  );
}
