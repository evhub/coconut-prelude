#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4954eef2

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Control/Distributed/Process/Closure.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.Closure (the distributed-process package): programs
that can be sent to other nodes.

    @remotable
    def greet(them: ProcessId, name: str) -> Process[Unit] = send(them, "Hello, " + name)

    spawn(nid, mkClosure(greet)(us, "Ada"))

A closure is a function that's defined in a module, by its name, and its
arguments, which are sent. (So both nodes' programs have to import the module.)
Those here make bigger ones from others: they can also be made by a function
that takes closures as its arguments, and uses unClosure.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.do_notation import do  #19 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import getSelfPid  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import link  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import match  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import matchIf  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import monitor  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import newChan  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import receiveWait  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import relay  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import send  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import unClosure  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import unlink  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import unmonitor  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import usend  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Process  #36 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessId  #36 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessMonitorNotification  #36 (line in Coconut source)
from prelude.Control.Distributed.Static import Closure  #39 (line in Coconut source)
from prelude.Control.Distributed.Static import mkClosure  #39 (line in Coconut source)
from prelude.Control.Distributed.Static import mkStatic  #39 (line in Coconut source)
from prelude.Control.Distributed.Static import mkStaticClosure  #39 (line in Coconut source)
from prelude.Control.Distributed.Static import remotable  #39 (line in Coconut source)


# (what a process that was spawned waits for, and what comes back from a call)
class Go(_coconut.collections.namedtuple("Go", ())):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ()  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

class Answer(_coconut.NamedTuple("Answer", [("pid", 'ProcessId'), ("value", 'T.Any')])):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('pid', 'value')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        pid: ProcessId  #50 (line in Coconut source)
        value: T.Any  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid, value,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid', 'value'))  #50 (line in Coconut source)


@remotable  #53 (line in Coconut source)
@_coconut_tco  #54 (line in Coconut source)
@_coconut_lazy_annotated  #54 (line in Coconut source)
def _returning(x: T.Any) -> Process[T.Any]:  #54 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(x)  #54 (line in Coconut source)



@remotable  #57 (line in Coconut source)
@_coconut_tco  #58 (line in Coconut source)
@_coconut_lazy_annotated  #58 (line in Coconut source)
def _identity(x: T.Any) -> Process[T.Any]:  #58 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(x)  #58 (line in Coconut source)



@remotable  #61 (line in Coconut source)
@do  #62 (line in Coconut source)
@_coconut_lazy_annotated  #63 (line in Coconut source)
async def _binding(m: Closure[Process[T.Any]], func: Closure[T.Any]) -> Process[T.Any]:  #63 (line in Coconut source)
    x = await (await unClosure(m))  #64 (line in Coconut source)
    return (await unClosure(func))(x)  #65 (line in Coconut source)



@remotable  #68 (line in Coconut source)
@do  #69 (line in Coconut source)
@_coconut_lazy_annotated  #70 (line in Coconut source)
async def _in_order(  #70 (line in Coconut source)
    m: Closure[Process[T.Any]],  #71 (line in Coconut source)
    n: Closure[Process[T.Any]]  #72 (line in Coconut source)
    ) -> Process[T.Any]:  #73 (line in Coconut source)
    await (await unClosure(m))  #74 (line in Coconut source)
    return await unClosure(n)  #75 (line in Coconut source)



@remotable  #78 (line in Coconut source)
@_coconut_lazy_annotated  #79 (line in Coconut source)
def _splitting(f: Closure[T.Any], g: Closure[T.Any]) -> T.Any:  #79 (line in Coconut source)
    return lambda pair: _split(f, g, pair)  #80 (line in Coconut source)



@do  #83 (line in Coconut source)
@_coconut_lazy_annotated  #84 (line in Coconut source)
async def _split(f: Closure[T.Any], g: Closure[T.Any], pair: T.Any) -> Process[T.Any]:  #84 (line in Coconut source)
    x = await (await unClosure(f))(pair[0])  #85 (line in Coconut source)
    y = await (await unClosure(g))(pair[1])  #86 (line in Coconut source)
    return pure((x, y))  #87 (line in Coconut source)



@remotable  #90 (line in Coconut source)
@_coconut_lazy_annotated  #91 (line in Coconut source)
def _sending(them: ProcessId) -> T.Any:  #91 (line in Coconut source)
    return _coconut_partial(send, them)  #91 (line in Coconut source)



@remotable  #94 (line in Coconut source)
@_coconut_tco  #95 (line in Coconut source)
@_coconut_lazy_annotated  #95 (line in Coconut source)
def _linking(them: ProcessId) -> Process[Unit]:  #95 (line in Coconut source)
    return _coconut_tail_call_of(link)(them)  #95 (line in Coconut source)



@remotable  #98 (line in Coconut source)
@_coconut_tco  #99 (line in Coconut source)
@_coconut_lazy_annotated  #99 (line in Coconut source)
def _unlinking(them: ProcessId) -> Process[Unit]:  #99 (line in Coconut source)
    return _coconut_tail_call_of(unlink)(them)  #99 (line in Coconut source)



@remotable  #102 (line in Coconut source)
@_coconut_tco  #103 (line in Coconut source)
@_coconut_lazy_annotated  #103 (line in Coconut source)
def _relaying(them: ProcessId) -> Process[T.Any]:  #103 (line in Coconut source)
    return _coconut_tail_call_of(relay)(them)  #103 (line in Coconut source)



@_coconut_tco  #106 (line in Coconut source)
def returnCP(x: T.Any) -> Closure[Process[T.Any]]:  #106 (line in Coconut source)
    """
    returnCP :: Static (SerializableDict a) -> a -> Closure (Process a)
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(mkClosure(_returning))(x)  #110 (line in Coconut source)


#: idCP :: Closure (CP a a)
#: -- a CP is a function to a Process
if not TYPE_CHECKING: _coconut_lazy_annotate_def(returnCP)  #106 (line in Coconut source)


idCP: Closure[T.Any] = mkStaticClosure(_identity)  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def bindCP(m: Closure[Process[T.Any]], func: Closure[T.Any]) -> Closure[Process[T.Any]]:  #118 (line in Coconut source)
    """
    bindCP :: Closure (Process a) -> CP a b -> Closure (Process b)
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(mkClosure(_binding))(m, func)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindCP)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def seqCP(  #125 (line in Coconut source)
    m: Closure[Process[T.Any]],  #126 (line in Coconut source)
    n: Closure[Process[T.Any]]  #127 (line in Coconut source)
    ) -> Closure[Process[T.Any]]:  #128 (line in Coconut source)
    """
    seqCP :: Closure (Process a) -> Closure (Process b) -> Closure (Process b)
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(mkClosure(_in_order))(m, n)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqCP)  #125 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def splitCP(f: Closure[T.Any], g: Closure[T.Any]) -> Closure[T.Any]:  #135 (line in Coconut source)
    """
    splitCP :: CP a c -> CP b d -> CP (a, b) (c, d)
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(mkClosure(_splitting))(f, g)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitCP)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def cpSend(them: ProcessId) -> Closure[T.Any]:  #142 (line in Coconut source)
    """
    cpSend :: Static (SerializableDict a) -> ProcessId -> CP a ()
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(mkClosure(_sending))(them)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cpSend)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def cpLink(them: ProcessId) -> Closure[Process[Unit]]:  #149 (line in Coconut source)
    """
    cpLink :: ProcessId -> Closure (Process ())
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(mkClosure(_linking))(them)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cpLink)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def cpUnlink(them: ProcessId) -> Closure[Process[Unit]]:  #156 (line in Coconut source)
    """
    cpUnlink :: ProcessId -> Closure (Process ())
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(mkClosure(_unlinking))(them)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cpUnlink)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def cpRelay(them: ProcessId) -> Closure[Process[T.Any]]:  #163 (line in Coconut source)
    """
    cpRelay :: ProcessId -> Closure (Process ())
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(mkClosure(_relaying))(them)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cpRelay)  #163 (line in Coconut source)


@remotable  #170 (line in Coconut source)
@do  #171 (line in Coconut source)
@_coconut_lazy_annotated  #172 (line in Coconut source)
async def _delayed(them: ProcessId, proc: Closure[Process[T.Any]]) -> Process[T.Any]:  #172 (line in Coconut source)
    """Run something once a process says so, unless that ends before it does."""  #173 (line in Coconut source)
    ref = await monitor(them)  #174 (line in Coconut source)
    go = await receiveWait([  #175 (line in Coconut source)
        match(Go, lambda _: pure(True)),  #176 (line in Coconut source)
        matchIf(ProcessMonitorNotification, lambda gone: gone.ref == ref, lambda _: pure(False))])  #177 (line in Coconut source)
    await unmonitor(ref)  #179 (line in Coconut source)
    return await unClosure(proc) if go else pure(())  #180 (line in Coconut source)



@_coconut_tco  #183 (line in Coconut source)
def cpDelayed(  #183 (line in Coconut source)
    them: ProcessId,  #184 (line in Coconut source)
    proc: Closure[Process[T.Any]]  #185 (line in Coconut source)
    ) -> Closure[Process[T.Any]]:  #186 (line in Coconut source)
    """
    cpDelayed :: ProcessId -> Closure (Process ()) -> Closure (Process ())
    -- waits until them sends Go()
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(mkClosure(_delayed))(them, proc)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cpDelayed)  #183 (line in Coconut source)


@remotable  #194 (line in Coconut source)
@do  #195 (line in Coconut source)
@_coconut_lazy_annotated  #196 (line in Coconut source)
async def _answering(them: ProcessId, proc: Closure[Process[T.Any]]) -> Process[T.Any]:  #196 (line in Coconut source)
    x = await (await unClosure(proc))  #197 (line in Coconut source)
    await usend(them, Answer(await getSelfPid, x))  #198 (line in Coconut source)
    # (or else, that this has ended could be known before the answer)
    ref = await monitor(them)  #200 (line in Coconut source)
    return receiveWait([  #201 (line in Coconut source)
        match(Go, lambda _: pure(())),  #202 (line in Coconut source)
        matchIf(ProcessMonitorNotification, lambda gone: gone.ref == ref, lambda _: pure(()))])  #203 (line in Coconut source)



@_coconut_tco  #207 (line in Coconut source)
def cpAnswer(them: ProcessId, proc: Closure[Process[T.Any]]) -> Closure[Process[T.Any]]:  #207 (line in Coconut source)
    """What a call does on the other node."""  #208 (line in Coconut source)
    return _coconut_tail_call_of(mkClosure(_answering))(them, proc)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cpAnswer)  #207 (line in Coconut source)


@remotable  #212 (line in Coconut source)
@do  #213 (line in Coconut source)
@_coconut_lazy_annotated  #214 (line in Coconut source)
async def _on_channel(them: ProcessId, proc: Closure[T.Any]) -> Process[T.Any]:  #214 (line in Coconut source)
    there, here = await newChan(T.Any)  #215 (line in Coconut source)
    await usend(them, Answer(await getSelfPid, there))  #216 (line in Coconut source)
    return (await unClosure(proc))(here)  #217 (line in Coconut source)



@_coconut_tco  #220 (line in Coconut source)
def cpChannel(them: ProcessId, proc: Closure[T.Any]) -> Closure[Process[T.Any]]:  #220 (line in Coconut source)
    """What spawnChannel does on the other node."""  #221 (line in Coconut source)
    return _coconut_tail_call_of(mkClosure(_on_channel))(them, proc)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cpChannel)  #220 (line in Coconut source)


__all__ = [  #225 (line in Coconut source)
    "remotable",  #226 (line in Coconut source)
    "mkStatic",  #227 (line in Coconut source)
    "mkClosure",  #228 (line in Coconut source)
    "mkStaticClosure",  #229 (line in Coconut source)
    "returnCP",  #230 (line in Coconut source)
    "idCP",  #231 (line in Coconut source)
    "bindCP",  #232 (line in Coconut source)
    "seqCP",  #233 (line in Coconut source)
    "splitCP",  #234 (line in Coconut source)
    "cpSend",  #235 (line in Coconut source)
    "cpLink",  #236 (line in Coconut source)
    "cpUnlink",  #237 (line in Coconut source)
    "cpRelay",  #238 (line in Coconut source)
    "cpDelayed"]  #239 (line in Coconut source)
