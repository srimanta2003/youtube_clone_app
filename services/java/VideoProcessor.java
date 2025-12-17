import java.io.OutputStream;
import java.net.InetSocketAddress;
import com.sun.net.httpserver.HttpServer;
import com.sun.net.httpserver.HttpHandler;
import com.sun.net.httpserver.HttpExchange;
public class VideoProcessor {
  public static void main(String[] args) throws Exception {
    HttpServer server=HttpServer.create(new InetSocketAddress(9002),0);
    server.createContext("/process",new Handler());
    server.setExecutor(null);
    server.start();
    System.out.println("java processor 9002");
  }
  static class Handler implements HttpHandler{
    public void handle(HttpExchange t){
      try{
        String query=t.getRequestURI().getQuery();
        String id="";
        if(query!=null && query.startsWith("id=")) id=query.substring(3);
        String body="{\"id\":\""+id+"\",\"processed\":true,\"meta\":{\"duration\":120}}";
        t.getResponseHeaders().add("Content-Type","application/json");
        t.sendResponseHeaders(200,body.getBytes().length);
        OutputStream os=t.getResponseBody();
        os.write(body.getBytes());
        os.close();
      }catch(Exception e){
        try{t.sendResponseHeaders(500,-1);}catch(Exception ex){}
      }
    }
  }
}