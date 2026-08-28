from tkinter import *
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkinter import filedialog
from tkinter import messagebox

root= Tk()
root.title('GUI Graph Maker')
root.geometry('400x300')
root.minsize(400,300)
root.maxsize(400,300)

name_label= Label(root, text= 'Graph Maker',bg='lightblue',fg='white',font='Roboto',width=50,padx=200,pady=25)
name_label.pack()

def save_figure():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",  
        filetypes=[("PNG files", "*.png"), ("All files", "*.*")],  
        title="Save Graph As")
    
    if file_path:  
        try:
            fig.savefig(file_path)
            print(f"Graph successfully saved at: {file_path}")
        except Exception as e:
            print(f"Error saving file: {e}")

def plot_bar(canvas,graph_title_var, xvalue_var, yvalue_var,x_label_var,y_label_var,color_value):

    title= graph_title_var.get()
    try:
        x_values= [int(x) for x in xvalue_var.get().split(",")]
        y_values= [int(y) for y in yvalue_var.get().split(",")]
    except ValueError:
        messagebox.showerror('Error',message='Please enter integer values only.')
    x_label = x_label_var.get()
    y_label = y_label_var.get()
    color = color_value.get()
    
    # Create the plot
    fig = Figure(figsize=(7, 5), dpi=100)
    ax = fig.add_subplot(111)
    ax.bar(x_values, y_values, color=color)
    ax.set_title(title)
    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)

    # Update canvas
    canvas.figure= fig
    canvas.draw()

def plot_hist(canvas,graph_title_var, xvalue_var, yvalue_var,x_label_var,y_label_var,color_value,e_color):

    title= graph_title_var.get()
    try:
        x_values= [int(x) for x in xvalue_var.get().split(",")]
        y_values= [int(y) for y in yvalue_var.get().split(",")]
    except ValueError:
        messagebox.showerror('Error',message='Please enter integer values only.')
    x_label = x_label_var.get()
    y_label = y_label_var.get()
    color = color_value.get()
    edge_color= e_color.get()

    # Create the plot
    fig = Figure(figsize=(7, 5), dpi=100)
    ax = fig.add_subplot(111)
    ax.hist(y_values,bins= x_values, color=color, edgecolor=edge_color)
    ax.set_title(title)
    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)

    # Update canvas
    canvas.figure= fig
    canvas.draw()

def plot_line(canvas,graph_title_var, xvalue_var, yvalue_var,x_label_var,y_label_var,color_value):

    try:
        title= graph_title_var.get()
        x_values= [int(x) for x in xvalue_var.get().split(",")]
        y_values= [int(y) for y in yvalue_var.get().split(",")]
    except ValueError:
        messagebox.showerror('Error', message='Please enter integer values only.')
    x_label = x_label_var.get()
    y_label = y_label_var.get()
    color = color_value.get()

    # Create the plot
    fig = Figure(figsize=(7, 5), dpi=100)
    ax = fig.add_subplot(111)
    ax.plot(x_values, y_values, color=color,)
    ax.set_title(title)
    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)
    
    # Update canvas
    canvas.figure= fig
    canvas.draw()


def bar_graph():
    global frame_3, graph_title_var, xvalue_var, yvalue_var, x_label_var, y_label_var, color_value
    # Create a new Toplevel window
    bar_plot = Toplevel(root)
    bar_plot.title("Graph Plot")
    bar_plot.geometry("1000x600")
    bar_plot.minsize(1000,600)
    bar_plot.maxsize(1000,600)

    frame_3 = Frame(bar_plot, bg="#C890A7", width=300, height=200)
    frame_3.pack(fill="both", expand=True)

    #bar graph plot label
    label_top_3= Label(frame_3, text= 'Bar Graph',
                               bg='#FBF5E5',fg='#3D3D3D',
                               font=('DancingScript',25))
    label_top_3.pack(side='top',anchor='n',fill=X)

#bar graph plot wale frame ke andar wala frame jisme entry widgets hoga
    frame_entry= Frame(frame_3,bg='#A35C7A',
                           width=250)
    frame_entry.pack(side='left',fill=Y,pady=1)
    frame_entry.pack_propagate(False)
#entry widgets
##GraphTitle
    graph_title_frame= Frame(frame_entry,bg='#EEEEEE',width=250)
    graph_title_frame.pack(fill=X,pady=10)

    graph_title_label= Label(graph_title_frame, text='Graph Title:',
                           bg='white',fg='#3D3D3D',font=('DancingScript',10))
    graph_title_label.pack(side='left',padx=15,pady=10)

    graph_title_var=StringVar()
    graph_title_entry= Entry(graph_title_frame,textvariable=graph_title_var,bg='white')
    graph_title_entry.pack(side='right',padx=10,pady=10)

##xvaluesentry
    xvalue_frame= Frame(frame_entry,bg='#EEEEEE',width=250)
    xvalue_frame.pack(fill=X,pady=10)

    xvalue_label= Label(xvalue_frame, text='X values:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    xvalue_label.pack(side='left',padx=15,pady=10)

    xvalue_var= StringVar()
    xvalue_entry= Entry(xvalue_frame, textvariable= xvalue_var,bg='white')
    xvalue_entry.pack(side='right',padx=10,pady=10)

##yvaluesentry
    yvalue_frame= Frame(frame_entry,bg='#EEEEEE',width=250)
    yvalue_frame.pack(fill=X,pady=10)

    yvalue_label= Label(yvalue_frame, text='Y values:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    yvalue_label.pack(side='left',padx=15,pady=10)

    yvalue_var= StringVar()
    yvalue_entry= Entry(yvalue_frame,textvariable=yvalue_var,bg='white')
    yvalue_entry.pack(side='right',padx=10,pady=10)

##xlabelentry
    xlabel_frame= Frame(frame_entry, bg='#EEEEEE',width=250)
    xlabel_frame.pack(fill=X,pady=10)
            
    x_label= Label(xlabel_frame, text='X-Label:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    x_label.pack(side='left',padx=15,pady=10)

    x_label_var= StringVar()
    x_label_entry= Entry(xlabel_frame, textvariable= x_label_var,bg='white')
    x_label_entry.pack(side='right',padx=10,pady=10)
##ylablentry
    ylabel_frame=Frame(frame_entry, bg='#EEEEEE',width=250)
    ylabel_frame.pack(fill=X,pady=10)

    y_label= Label(ylabel_frame, text='Y-Label:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    y_label.pack(side='left',padx=15,pady=10)

    y_label_var= StringVar()
    y_label_entry= Entry(ylabel_frame,textvariable= y_label_var,bg='white')
    y_label_entry.pack(side='right',padx=10,pady=10)
##colordrop_down
    color_frame= Frame(frame_entry, bg='#EEEEEE',width=250)
    color_frame.pack(fill=X,pady=10)

    color_label=Label(color_frame, text='Line Color:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    color_label.pack(side='left',padx=10,pady=10)

    color_value= StringVar()
    color_value.set('Black')
    color_dwn= OptionMenu(color_frame, color_value,'Black','Blue','Cyan','Magenta','Red','Green','Yellow')
    color_dwn.pack(side='right',padx=40,pady=10)

##create button
    create_button= Button(frame_entry,text='Create',pady=5,width=20,font=('Arial',10,'bold'),
                          command=lambda: plot_bar(canvas, graph_title_var, xvalue_var, yvalue_var,x_label_var,y_label_var,color_value))
    create_button.pack(pady=10)

##save button
    save_button= Button(frame_entry,text='Save',pady=5,width=20,font=('Arial',10,'bold'),command=save_figure)
    save_button.pack(pady=10)

    canvas_frame = Frame(frame_3)
    canvas_frame.pack(side='right',fill= 'both', expand= True)

    canvas= FigureCanvasTkAgg(Figure(figsize=(7,5),dpi=100),master=canvas_frame)
    canvas.get_tk_widget().pack(fill='both', expand=True)


def histo_g():
    global frame_4, graph_title_var, xvalue_var, yvalue_var, x_label_var, y_label_var, color_value, ecolor_value
    # Create a new Toplevel window
    histo_g = Toplevel(root)
    histo_g.title("Histogram Plot")  
    histo_g.geometry("1000x600")
    histo_g.minsize(1000,600)
    histo_g.maxsize(1000,600)

    frame_4 = Frame(histo_g, bg="#C890A7", width=300, height=200)
    frame_4.pack(fill="both", expand=True)

    #bar graph plot label
    label_top_3= Label(frame_4, text= 'Histogram',
                               bg='#FBF5E5',fg='#3D3D3D',
                               font=('DancingScript',25))
    label_top_3.pack(side='top',anchor='n',fill=X)

#bar graph plot wale frame ke andar wala frame jisme entry widgets hoga
    frame_entry= Frame(frame_4,bg='#A35C7A',
                           width=250)
    frame_entry.pack(side='left',fill=Y,pady=1)
    frame_entry.pack_propagate(False)
#entry widgets
##GraphTitle
    graph_title_frame= Frame(frame_entry,bg='#EEEEEE',width=250)
    graph_title_frame.pack(fill=X,pady=10)

    graph_title_label= Label(graph_title_frame, text='Graph Title:',
                           bg='white',fg='#3D3D3D',font=('DancingScript',10))
    graph_title_label.pack(side='left',padx=15,pady=10)

    graph_title_var=StringVar()
    graph_title_entry= Entry(graph_title_frame,textvariable=graph_title_var,bg='white')
    graph_title_entry.pack(side='right',padx=10,pady=10)

##xvaluesentry
    xvalue_frame= Frame(frame_entry,bg='#EEEEEE',width=250)
    xvalue_frame.pack(fill=X,pady=10)

    xvalue_label= Label(xvalue_frame, text='Range(e.g.10,20,30):',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    xvalue_label.pack(side='left',padx=15,pady=10)

    xvalue_var= StringVar()
    xvalue_entry= Entry(xvalue_frame, textvariable= xvalue_var,bg='white')
    xvalue_entry.pack(side='right',padx=10,pady=10)

##yvaluesentry
    yvalue_frame= Frame(frame_entry,bg='#EEEEEE',width=250)
    yvalue_frame.pack(fill=X,pady=10)

    yvalue_label= Label(yvalue_frame, text='Y values:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    yvalue_label.pack(side='left',padx=15,pady=10)

    yvalue_var= StringVar()
    yvalue_entry= Entry(yvalue_frame,textvariable=yvalue_var,bg='white')
    yvalue_entry.pack(side='right',padx=10,pady=10)

##xlabelentry
    xlabel_frame= Frame(frame_entry, bg='#EEEEEE',width=250)
    xlabel_frame.pack(fill=X,pady=10)
            
    x_label= Label(xlabel_frame, text='X-Label:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    x_label.pack(side='left',padx=15,pady=10)

    x_label_var= StringVar()
    x_label_entry= Entry(xlabel_frame, textvariable= x_label_var,bg='white')
    x_label_entry.pack(side='right',padx=10,pady=10)
##ylablentry
    ylabel_frame=Frame(frame_entry, bg='#EEEEEE',width=250)
    ylabel_frame.pack(fill=X,pady=10)

    y_label= Label(ylabel_frame, text='Y-Label:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    y_label.pack(side='left',padx=15,pady=10)

    y_label_var= StringVar()
    y_label_entry= Entry(ylabel_frame,textvariable= y_label_var,bg='white')
    y_label_entry.pack(side='right',padx=10,pady=10)
##colordrop_down
    color_frame= Frame(frame_entry, bg='#EEEEEE',width=250)
    color_frame.pack(fill=X,pady=10)

    color_label=Label(color_frame, text='Color:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    color_label.pack(side='left',padx=10,pady=10)

    color_value= StringVar()
    color_value.set('Black')
    color_dwn= OptionMenu(color_frame, color_value,'Black','Blue','Cyan','Magenta','Red','Green','Yellow')
    color_dwn.pack(side='right',padx=40,pady=10)

##edgecolord_dwn
    ecolor_frame = Frame(frame_entry, bg='#EEEEEE',width=250)
    ecolor_frame.pack(fill=X)

    ecolor_label=Label(ecolor_frame, text='Edge Color:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    ecolor_label.pack(side='left',padx=10,pady=10)

    ecolor_value= StringVar()
    ecolor_value.set('red')
    ecolor_dwn= OptionMenu(ecolor_frame, ecolor_value,'Black','Blue','Cyan','Magenta','Red','Green','Yellow')
    ecolor_dwn.pack(side='right',padx=40,pady=10)

##create button
    create_button= Button(frame_entry,text='Create',pady=5,width=20,font=('Arial',10,'bold'),
                          command=lambda: plot_hist(canvas, graph_title_var, xvalue_var, yvalue_var,x_label_var,y_label_var,color_value,ecolor_value))
    create_button.pack(pady=10)

##save button
    save_button= Button(frame_entry,text='Save',pady=5,width=20,font=('Arial',10,'bold'),command=save_figure)
    save_button.pack(pady=10)

    canvas_frame = Frame(frame_4)
    canvas_frame.pack(side='right',fill= 'both', expand= True)

    canvas= FigureCanvasTkAgg(Figure(figsize=(7,5),dpi=100),master=canvas_frame)
    canvas.get_tk_widget().pack(fill='both', expand=True)

def line_graph():
    global frame_1, graph_title_var, xvalue_var, yvalue_var, x_label_var, y_label_var, color_value
    # Create a new Toplevel window
    line_graph = Toplevel(root)
    line_graph.title("Line Graph Plot")
    line_graph.geometry("1000x600")
    line_graph.minsize(1000,600)
    line_graph.maxsize(1000,600)

    frame_1 = Frame(line_graph, bg="#C890A7", width=300, height=200)
    frame_1.pack(fill="both", expand=True)

    #bar graph plot label
    label_line= Label(frame_1, text= 'Line Graph',
                               bg='#FBF5E5',fg='#3D3D3D',
                               font=('DancingScript',25))
    label_line.pack(side='top',anchor='n',fill=X)

#bar graph plot wale frame ke andar wala frame jisme entry widgets hoga
    frame_entry= Frame(frame_1,bg='#A35C7A',
                           width=250)
    frame_entry.pack(side='left',fill=Y,pady=1)
    frame_entry.pack_propagate(False)
#entry widgets
##GraphTitle
    graph_title_frame= Frame(frame_entry,bg='#EEEEEE',width=250)
    graph_title_frame.pack(fill=X,pady=10)

    graph_title_label= Label(graph_title_frame, text='Graph Title:',
                           bg='white',fg='#3D3D3D',font=('DancingScript',10))
    graph_title_label.pack(side='left',padx=15,pady=10)

    graph_title_var=StringVar()
    graph_title_entry= Entry(graph_title_frame,textvariable=graph_title_var,bg='white')
    graph_title_entry.pack(side='right',padx=10,pady=10)

##xvaluesentry
    xvalue_frame= Frame(frame_entry,bg='#EEEEEE',width=250)
    xvalue_frame.pack(fill=X,pady=10)

    xvalue_label= Label(xvalue_frame, text='X values:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    xvalue_label.pack(side='left',padx=15,pady=10)

    xvalue_var= StringVar()
    xvalue_entry= Entry(xvalue_frame, textvariable= xvalue_var,bg='white')
    xvalue_entry.pack(side='right',padx=10,pady=10)

##yvaluesentry
    yvalue_frame= Frame(frame_entry,bg='#EEEEEE',width=250)
    yvalue_frame.pack(fill=X,pady=10)

    yvalue_label= Label(yvalue_frame, text='Y values:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    yvalue_label.pack(side='left',padx=15,pady=10)

    yvalue_var= StringVar()
    yvalue_entry= Entry(yvalue_frame,textvariable=yvalue_var,bg='white')
    yvalue_entry.pack(side='right',padx=10,pady=10)

##xlabelentry
    xlabel_frame= Frame(frame_entry, bg='#EEEEEE',width=250)
    xlabel_frame.pack(fill=X,pady=10)
            
    x_label= Label(xlabel_frame, text='X-Label:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    x_label.pack(side='left',padx=15,pady=10)

    x_label_var= StringVar()
    x_label_entry= Entry(xlabel_frame, textvariable= x_label_var,bg='white')
    x_label_entry.pack(side='right',padx=10,pady=10)
##ylablentry
    ylabel_frame=Frame(frame_entry, bg='#EEEEEE',width=250)
    ylabel_frame.pack(fill=X,pady=10)

    y_label= Label(ylabel_frame, text='Y-Label:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    y_label.pack(side='left',padx=15,pady=10)

    y_label_var= StringVar()
    y_label_entry= Entry(ylabel_frame,textvariable= y_label_var,bg='white')
    y_label_entry.pack(side='right',padx=10,pady=10)
##colordrop_down
    color_frame= Frame(frame_entry, bg='#EEEEEE',width=250)
    color_frame.pack(fill=X)

    color_label=Label(color_frame, text='Line Color:',bg='white',fg='#3D3D3D',font=('DancingScript',10))
    color_label.pack(side='left',padx=10,pady=10)

    color_value= StringVar()
    color_value.set('Black')
    color_dwn= OptionMenu(color_frame, color_value,'Black','Blue','Cyan','Magenta','Red','Green','Yellow')
    color_dwn.pack(side='right',padx=40,pady=10)

##create button
    create_button= Button(frame_entry,text='Create',pady=5,width=20,font=('Arial',10,'bold'),
                          command=lambda: plot_line(canvas, graph_title_var, xvalue_var, yvalue_var,x_label_var,y_label_var,color_value))
    create_button.pack(pady=10)

##save button
    save_button= Button(frame_entry,text='Save',pady=5,width=20,font=('Arial',10,'bold'),command=save_figure)
    save_button.pack(pady=10)

##canvas 
    canvas_frame = Frame(frame_1)
    canvas_frame.pack(side='right',fill= 'both', expand= True)

    canvas= FigureCanvasTkAgg(Figure(figsize=(7,5),dpi=100),master=canvas_frame)
    canvas.get_tk_widget().pack(fill='both', expand=True)


def main_window():
    #Setting up main window Frame widget
    Frame_1= Frame(root, bg= 'pink',width=350, height= 200,relief= 'sunken')
    Frame_1.pack(anchor='center', pady=10, padx=25, fill='both',expand=True)

        ##welcome label 1 
    welcome_label= Label(Frame_1,text='WELCOME',bg='#D99D81',fg='white',font=('Arial',30))
    welcome_label.pack(side='top',anchor='n',pady=10,fill=X)

        ##graph type label 2
    graphtype_label= Label(Frame_1, text='Choose the graph type you want to create.',bg='#D99D81',fg='white',font=("Arial",10))
    graphtype_label.pack(anchor='center',pady=10)

        ## Frame for buttons
    button_frame = Frame(Frame_1, bg='pink')
    button_frame.pack(anchor='center', pady=10)

        ##graph type buttons
    bar_button= Button(button_frame,text='Bar',padx=10, pady=5, command= bar_graph)
    bar_button.pack(side='left',padx=10)

    hist_button= Button(button_frame,text='Histogram',padx=10, pady=5, command= histo_g)
    hist_button.pack(side='left',padx=10)

    line_button= Button(button_frame,text='Line',padx=10, pady=5, command= line_graph)
    line_button.pack(side='left',padx=10)
    
main_window()

#root.mainloop()
root.mainloop()
    
