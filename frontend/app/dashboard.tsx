import { View, Text, Image, Pressable } from "react-native";
import { useEffect, useState } from "react";
import { useRouter } from "expo-router";
import api from "../src/api/client";
import { getToken } from "../src/storage/auth";




export default function Dashboard() {
  const [videos, setVideos] = useState<any[]>([]);
  const router = useRouter();

  useEffect(() => {
    const loadVideos = async () => {
      const token = await getToken();
      const res = await api.get("/dashboard", {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      });
      setVideos(res.data.videos);
    };

    loadVideos();
  }, []);

  return (
    <View style={{ padding: 16 }}>
      <Text style={{ fontSize: 20, marginBottom: 12 }}>Dashboard</Text>

      {videos.map((video) => (
        <Pressable
          key={video.id}
          onPress={() =>
            router.push({
              pathname: "/player",
              params: {
                id: video.id,
                token: video.playback_token,
              },
            })
          }
          style={{ marginBottom: 16 }}
        >
          <Image
            source={{ uri: video.thumbnail_url }}
            style={{ width: "100%", height: 200 }}
          />
          <Text>{video.title}</Text>
          <Text>{video.description}</Text>
        </Pressable>
      ))}
    </View>
  );
}
