from flask import Flask, request, jsonify
import psycopg2

app = Flask(__name__)

#database configuration
DB_HOST = 'localhost'
DB_NAME = 'postgres'
DB_USER = 'postgres'
DB_PASSWORD = '1616'

def get_db_connection():
    connection = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )
    return connection

def create_tb_if_not_exist():
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ToDo(
            task_id SERIAL PRIMARY KEY,
            title TEXT NOT NULL,
            discription TEXT NOT NULL,
            status TEXT DEFAULT 'pending'
        );
    """)
    connection.commit()
    cursor.close()
    connection.close()

create_tb_if_not_exist()

@app.route("/add_task", methods=['POST'])
def add_task():
    title = request.json['title']
    discription = request.json['description']
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO ToDo (title, discription)
        VALUES (%s, %s)
    """, (title, discription))
    connection.commit()
    cursor.close()
    connection.close()
    return jsonify({"message": "Task added successfully"}), 201

@app.route("/get_tasks", methods=['GET'])
def get_tasks():
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT * FROM ToDo;
    """)
    tasks = cursor.fetchall()
    cursor.close()
    connection.close()
    result = [
        {"task_id": task[0],
         "title": task[1],
         "discription": task[2],
         "status": task[3]} for task in tasks
    ]
    return jsonify(result), 200


@app.route('/update_task', methods=['PUT'])
def update_task():
    task_id = request.args.get('task_id')
    title = request.json['title']
    discription = request.json['discription']
    status = request.json['status']
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("""
        UPDATE ToDo
        SET title=%s, discription=%s, status=%s WHERE task_id=%s;
    """, (title, discription, status, task_id))
    connection.commit()
    cursor.close()
    connection.close()
    return jsonify({"message": "Task updated successfully"}), 200

@app.route('/update_status', methods=['PUT'])
def update_status():
    task_id = request.args.get('task_id')
    status = request.json['status']
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("""
        UPDATE ToDo
        SET  status=%s WHERE task_id=%s;
    """, (status, task_id))
    connection.commit()
    cursor.close()
    connection.close()
    return jsonify({"message": "Task updated successfully"}), 200

@app.route('/delete_task', methods=['DELETE'])
def delete_task():
    task_id = request.args.get('task_id')
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("""
        DELETE FROM ToDo WHERE task_id=%s;
    """, (task_id,))
    connection.commit()
    cursor.close()
    connection.close()
    return jsonify({"message": "Task deleted successfully"}), 200

if __name__ == '__main__':
    app.run(debug=True)