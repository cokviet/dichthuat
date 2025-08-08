// App.js
import React, { useState } from 'react';
import {
  StyleSheet,
  Text,
  View,
  TextInput,
  TouchableOpacity,
  Alert,
  SafeAreaView,
  ActivityIndicator,
  ScrollView,
} from 'react-native';

const BACKEND_URL = 'http://192.168.1.10:8000';
const SEARCH_ENDPOINT = `${BACKEND_URL}/api/search/`;

export default function App() {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [isCokToVietnamese, setIsCokToVietnamese] = useState(true);

  // Hàm xử lý khi người dùng nhấn nút "Dịch"
  const handleTranslate = async () => {
    if (!query.trim()) {
      Alert.alert('Lỗi', 'Vui lòng nhập từ hoặc câu để tìm kiếm.');
      return;
    }

    setLoading(true);
    setResults([]);

    try {
      const lang = isCokToVietnamese ? 'ethnic' : 'kinh';
      
      const response = await fetch(SEARCH_ENDPOINT, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          query: query,
          lang: lang,
        }),
      });

      if (!response.ok) {
        throw new Error(`Server returned status: ${response.status}`);
      }

      const data = await response.json();
      setResults(data);
    } catch (error) {
      console.error('Lỗi khi gọi API tìm kiếm:', error);
      Alert.alert('Lỗi', 'Có lỗi xảy ra khi tìm kiếm. Vui lòng thử lại sau.');
    } finally {
      setLoading(false);
    }
  };

  const toggleLanguageMode = () => {
    setIsCokToVietnamese(!isCokToVietnamese);
    setQuery('');
    setResults([]);
  };

  return (
    <SafeAreaView style={styles.container}>
      <ScrollView contentContainerStyle={styles.scrollContent}>
        <View style={styles.header}>
          <Text style={styles.title}>Bản Sắc Việt</Text>
          <Text style={styles.subtitle}>Ứng dụng dịch thuật ngôn ngữ Cok - Việt</Text>
        </View>
        
        <TextInput
          style={styles.input}
          placeholder={isCokToVietnamese ? 'Nhập từ tiếng Cok...' : 'Nhập từ tiếng Kinh...'}
          placeholderTextColor="#999"
          value={query}
          onChangeText={setQuery}
          autoCorrect={false}
          multiline={false}
        />
        
        <TouchableOpacity 
          style={[styles.button, styles.translateButton]}
          onPress={handleTranslate}
          disabled={loading}
        >
          {loading ? (
            <ActivityIndicator color="#fff" />
          ) : (
            <Text style={styles.buttonText}>Tìm kiếm</Text>
          )}
        </TouchableOpacity>

        <TouchableOpacity 
          style={[styles.button, styles.toggleButton]}
          onPress={toggleLanguageMode}
          disabled={loading}
        >
          <Text style={styles.buttonText}>
            Chế độ: {isCokToVietnamese ? 'Cok → Kinh' : 'Kinh → Cok'}
          </Text>
        </TouchableOpacity>

        <View style={styles.resultContainer}>
          <Text style={styles.resultTitle}>Kết quả:</Text>
          {results.length > 0 ? (
            results.map((item, index) => (
              <View key={index} style={styles.resultItem}>
                <Text style={styles.resultLabel}>Từ tiếng {isCokToVietnamese ? 'Cok' : 'Kinh'}:</Text>
                <Text style={styles.resultText}>
                  {isCokToVietnamese ? item.ethnic_text : item.kinh_text}
                </Text>
                <Text style={[styles.resultLabel, { marginTop: 10 }]}>Dịch tiếng {isCokToVietnamese ? 'Kinh' : 'Cok'}:</Text>
                <Text style={styles.resultText}>
                  {isCokToVietnamese ? item.kinh_text : item.ethnic_text}
                </Text>
                {item.description && (
                  <Text style={styles.descriptionText}>
                    Mô tả: {item.description}
                  </Text>
                )}
              </View>
            ))
          ) : (
            <Text style={styles.noResultsText}>
              {loading ? 'Đang tìm kiếm...' : 'Không tìm thấy kết quả nào.'}
            </Text>
          )}
        </View>
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#f0f4f8',
    padding: 20,
  },
  scrollContent: {
    alignItems: 'center',
    paddingVertical: 20,
  },
  header: {
    width: '100%',
    alignItems: 'center',
    marginBottom: 30,
  },
  title: {
    fontSize: 32,
    fontWeight: 'bold',
    color: '#004a7c',
  },
  subtitle: {
    fontSize: 16,
    color: '#666',
    marginTop: 5,
  },
  input: {
    width: '100%',
    height: 60,
    backgroundColor: '#fff',
    borderColor: '#e0e0e0',
    borderWidth: 1,
    borderRadius: 12,
    paddingHorizontal: 20,
    marginBottom: 15,
    fontSize: 16,
    color: '#333',
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 4,
    elevation: 3,
  },
  button: {
    width: '100%',
    padding: 18,
    borderRadius: 12,
    alignItems: 'center',
    marginBottom: 10,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.2,
    shadowRadius: 4,
    elevation: 5,
  },
  translateButton: {
    backgroundColor: '#007bff',
  },
  toggleButton: {
    backgroundColor: '#6c757d',
  },
  buttonText: {
    color: '#fff',
    fontWeight: 'bold',
    fontSize: 18,
  },
  resultContainer: {
    width: '100%',
    marginTop: 20,
    borderTopWidth: 1,
    borderTopColor: '#e0e0e0',
    paddingTop: 20,
  },
  resultTitle: {
    fontSize: 22,
    fontWeight: 'bold',
    marginBottom: 15,
    color: '#333',
  },
  resultItem: {
    backgroundColor: '#fff',
    padding: 20,
    borderRadius: 12,
    marginBottom: 15,
    borderWidth: 1,
    borderColor: '#e0e0e0',
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 4,
    elevation: 3,
  },
  resultLabel: {
    fontSize: 14,
    color: '#666',
    fontWeight: 'bold',
    marginBottom: 5,
  },
  resultText: {
    fontSize: 18,
    color: '#333',
  },
  descriptionText: {
    fontSize: 15,
    color: '#777',
    fontStyle: 'italic',
    marginTop: 8,
  },
  noResultsText: {
    textAlign: 'center',
    color: '#aaa',
    fontStyle: 'italic',
    marginTop: 20,
  }
});
