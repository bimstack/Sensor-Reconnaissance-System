using System;
using System.IO.Ports;
using System.Windows.Forms;

namespace MyNamespace
{
    class MySerial
    {
        private int[] x;
        private int[] y;
        private int[] z;
        private int cnt;
        private SerialPort serialPort1;
        private ComboBox cmbPort;
        private RichTextBox richTextBox1;
        private ListBox listBox1;
        private ListBox listBox2;

        public MySerial()
        {
            InitializeCoordinates();
            SerialPortInitialize();
        }

        private void InitializeCoordinates()
        {
            x = new int[20];
            y = new int[20];
            z = new int[20];
        }

        private void SerialPortInitialize()
        {
            cmbPort.BeginUpdate();
            foreach (string comport in SerialPort.GetPortNames())
            {
                cmbPort.Items.Add(comport);
            }
            cmbPort.EndUpdate();

            serialPort1 = new SerialPort();
            serialPort1.BaudRate = 9600;
            serialPort1.Parity = Parity.None;
            serialPort1.StopBits = StopBits.One;
            serialPort1.DataBits = 8;
            serialPort1.Handshake = Handshake.None;
            serialPort1.PortName = cmbPort.SelectedItem.ToString();
            serialPort1.Open();
            serialPort1.DataReceived += new SerialDataReceivedEventHandler(serialPort1_DataReceived);
        }

        private void serialPort1_DataReceived(object sender, SerialDataReceivedEventArgs e)
        {
            if (serialPort1.IsOpen)
            {
                string str = serialPort1.ReadLine();
                x[cnt] = Convert.ToInt32(str[1]) - 48;
                y[cnt] = Convert.ToInt32(str[4]) - 48;
                z[cnt] = Convert.ToInt32(str[7]) - 48;

                richTextBox1.Text += str;
                listBox1.Items.Add(str);
            }

            cnt++;

            if (cnt == 20)
            {
                cnt = 0;
                string str;
                listBox2.Items.Clear();
                for (int i = 0; i < 20; i++)
                {
                    str = "(" + x[i] + ", " + y[i] + ", " + z[i] + ")";
                    listBox2.Items.Add(str);
                }
            }
        }
    }
}
