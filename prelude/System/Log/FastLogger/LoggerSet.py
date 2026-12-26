#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x45d09cfe

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/System/Log/FastLogger/LoggerSet.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Log.FastLogger.LoggerSet: where log messages go, with a buffer that
they wait in until there are enough of them to write.

    logs = unIO(newFileLoggerSet(defaultBufSize, "app.log"))
    unIO(pushLogStrLn(logs, "started"))
    unIO(rmLoggerSet(logs))    # writes what's still in the buffer

What's in the buffer is written soon after a message is added, at most once a
second, or as soon as it's full. If it can't be written it's lost, rather than
stopping a program because of its log.

Haskell has a buffer for each of the cores that a program runs on, so that
threads don't wait for each other. Python's threads take turns anyway, so
there's one buffer here, and messages are always in order; the N functions
take a number of buffers all the same.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import os as _os  #19 (line in Coconut source)
import sys as _sys  #20 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)

from prelude.base.classes import bind  #23 (line in Coconut source)
from prelude.base.classes import pure  #23 (line in Coconut source)
from prelude.base.do_notation import do  #24 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #25 (line in Coconut source)
from prelude.base.io import IO  #26 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import Unit  #27 (line in Coconut source)
from prelude.base.types import maybe  #27 (line in Coconut source)
from prelude.base.types import nothing  #27 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #28 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVarMasked  #28 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #28 (line in Coconut source)
from prelude.Control.Debounce import DebounceSettings  #29 (line in Coconut source)
from prelude.Control.Debounce import mkDebounce  #29 (line in Coconut source)
from prelude.Control.Exception import throwIO  #30 (line in Coconut source)
from prelude.System.IO.Error import illegalOperationErrorType  #31 (line in Coconut source)
from prelude.System.IO.Error import ioeSetErrorString  #31 (line in Coconut source)
from prelude.System.IO.Error import mkIOError  #31 (line in Coconut source)
from prelude.System.Log.FastLogger.LogStr import LogStr  #36 (line in Coconut source)
from prelude.System.Log.FastLogger.LogStr import toLogStr  #36 (line in Coconut source)


#: type BufSize = Int
#: -- in bytes
if TYPE_CHECKING:  #41 (line in Coconut source)
    BufSize = _coconut.TypeAliasType("BufSize", 'int')  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    BufSize = _coconut_type_alias('BufSize', 'int', _coconut.globals())  #41 (line in Coconut source)


#: defaultBufSize :: BufSize
defaultBufSize = 4096  #44 (line in Coconut source)


class _Output(_coconut.NamedTuple("_Output", [("write", '_coconut.typing.Callable[[bytes], T.Any]'), ("close", '_coconut.typing.Callable[[], T.Any]')])):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('write', 'close')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        write: _coconut.typing.Callable[[bytes], T.Any]  #47 (line in Coconut source)
        close: _coconut.typing.Callable[[], T.Any]  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (write, close,) = _coconut.data_field_getters(2)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('write', 'close'))  #47 (line in Coconut source)


class _Buffer(_coconut.NamedTuple("_Buffer", [("output", '_coconut.typing.Optional[_Output]'), ("waiting", 'LogStr')])):  #50 (line in Coconut source)
    """Where to write, unless it's closed, and what's waiting for that."""  #51 (line in Coconut source)


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('output', 'waiting')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        output: _coconut.typing.Optional[_Output]  #50 (line in Coconut source)
        waiting: LogStr  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (output, waiting,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('output', 'waiting'))  #50 (line in Coconut source)

class LoggerSet(_coconut.NamedTuple("LoggerSet", [("path", 'Maybe[str]'), ("size", 'BufSize'), ("buffer", 'MVar[_Buffer]'), ("flushSoon", 'IO[Unit]')])):  #54 (line in Coconut source)
    """
    data LoggerSet
    """  #62 (line in Coconut source)

    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('path', 'size', 'buffer', 'flushSoon')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        path: Maybe[str]  #54 (line in Coconut source)
        size: BufSize  #54 (line in Coconut source)
        buffer: MVar[_Buffer]  #54 (line in Coconut source)
        flushSoon: IO[Unit]  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, size, buffer, flushSoon,) = _coconut.data_field_getters(4)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

    def __repr__(self) -> str:  #64 (line in Coconut source)
        return f"<LoggerSet {maybe('', repr, self.path)}>"  #64 (line in Coconut source)


    # Outputs:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'size', 'buffer', 'flushSoon'))  #64 (line in Coconut source)

def _write_all(fd: int, text: bytes) -> None:  #70 (line in Coconut source)
    written = _os.write(fd, text)  #71 (line in Coconut source)
    if written < len(text):  #72 (line in Coconut source)
        _write_all(fd, text[written:])  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_all)  #70 (line in Coconut source)


def _fd_output(fd: int, close: bool) -> _Output:  #76 (line in Coconut source)
    return _Output(  #76 (line in Coconut source)
        _coconut_partial(_write_all, fd), lambda: _os.close(fd) if close else None)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fd_output)  #76 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _open_file(path: str) -> _Output:  #81 (line in Coconut source)
    return _coconut_tail_call_of(_fd_output)(  #82 (line in Coconut source)
        _os.open(  #83 (line in Coconut source)
            path,  #84 (line in Coconut source)
            _os.O_CREAT | _os.O_WRONLY | _os.O_APPEND | getattr(_os, "O_BINARY", 0),  #85 (line in Coconut source)
            0o644), True)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_file)  #81 (line in Coconut source)


def _stream_output(stream: _coconut.typing.Callable[[], T.Any]) -> _Output:  #92 (line in Coconut source)
    """sys.stdout or sys.stderr, after whatever else has been written to it."""  #93 (line in Coconut source)

    def write(text: bytes) -> None:  #95 (line in Coconut source)
        stream().write(text.decode(errors="replace"))  #96 (line in Coconut source)
        stream().flush()  #97 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write, None, lambda: {"bytes": lambda: bytes})  #95 (line in Coconut source)


    return _Output(write, lambda: None)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_output)  #92 (line in Coconut source)


def _write(output: _Output, text: LogStr) -> None:  #102 (line in Coconut source)
    try:  #103 (line in Coconut source)
        if text:  #104 (line in Coconut source)
            output.write(text.build())  #105 (line in Coconut source)
    except (OSError, ValueError):  #106 (line in Coconut source)
        pass  #107 (line in Coconut source)


# Buffers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #102 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def _changing(logs: LoggerSet, change: _coconut.typing.Callable[[_Buffer], (_coconut.typing.Tuple[_Buffer, _coconut_typevar_A_0])]) -> IO[_coconut_typevar_A_0]:  #113 (line in Coconut source)
    return _coconut_tail_call_of(modifyMVarMasked)(logs.buffer, lambda buffer: IO(lambda: change(buffer)))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changing)  #113 (line in Coconut source)


if TYPE_CHECKING:  #117 (line in Coconut source)
    def _pushed(logs: LoggerSet, msg: LogStr, buffer: _Buffer) -> (_coconut.typing.Tuple[_Buffer, IO[Unit]]):  #117 (line in Coconut source)
        """The buffer with a message in it, and what to do next."""  #117 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #117 (line in Coconut source)
            if _coconut.isinstance(buffer, _Buffer):  #117 (line in Coconut source)
                pass  #117 (line in Coconut source)
            else:  #117 (line in Coconut source)
                _coconut.match_must_be_total(buffer)  #117 (line in Coconut source)
        if _coconut.isinstance(buffer, _Buffer) and buffer.output is None and _coconut.bool():  #120 (line in Coconut source)
            _coconut_case_buffer_0 = buffer  #120 (line in Coconut source)
            return (_coconut_case_buffer_0, throwIO(_removed(logs)))  #120 (line in Coconut source)
        if _coconut.isinstance(buffer, _Buffer):  #121 (line in Coconut source)
            _coconut_case_output_0 = _coconut_sentinel  #121 (line in Coconut source)
            _coconut_case_waiting_0 = buffer.waiting  #121 (line in Coconut source)
            if not _coconut_case_waiting_0 and len(msg) <= logs.size:  #121 (line in Coconut source)
                return (_Buffer(_coconut_case_output_0, msg), logs.flushSoon)  #122 (line in Coconut source)
        # (what was there already is going to be flushed soon, and this along with it)
        if _coconut.isinstance(buffer, _Buffer):  #124 (line in Coconut source)
            _coconut_case_output_1 = _coconut_case_waiting_1 = _coconut_sentinel  #124 (line in Coconut source)
            if len(_coconut_case_waiting_1) + len(msg) <= logs.size:  #124 (line in Coconut source)
                return (_Buffer(_coconut_case_output_1, (_coconut_op_U3c_U3e)(_coconut_case_waiting_1, msg)), _done)  #125 (line in Coconut source)
        if _coconut.isinstance(buffer, _Buffer):  #126 (line in Coconut source)
            _coconut_case_output_2 = _coconut_case_waiting_2 = _coconut_sentinel  #126 (line in Coconut source)
            if len(msg) <= logs.size:  #126 (line in Coconut source)
                _write(_coconut_case_output_2, _coconut_case_waiting_2)  #127 (line in Coconut source)
                return (_Buffer(_coconut_case_output_2, msg), _done)  #128 (line in Coconut source)
        if _coconut.isinstance(buffer, _Buffer):  #129 (line in Coconut source)
            _coconut_case_output_3 = _coconut_case_waiting_3 = _coconut_sentinel  #129 (line in Coconut source)
            _write(_coconut_case_output_3, (_coconut_op_U3c_U3e)(_coconut_case_waiting_3, msg))  #130 (line in Coconut source)
            return (_Buffer(_coconut_case_output_3, _nothing_waiting), _done)  #131 (line in Coconut source)


        raise _coconut.NotImplementedError  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    @_coconut_match_params('0 logs, msg, buffer', {"logs": 'LoggerSet', "msg": 'LogStr', "buffer": '_Buffer', "return": '(_coconut.typing.Tuple[_Buffer, IO[Unit]])'})  #117 (line in Coconut source)
    def _pushed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """The buffer with a message in it, and what to do next."""  #117 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #117 (line in Coconut source)
        if not _coconut_match_check_0:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("logs" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("buffer" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_set_name_logs = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("buffer")  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Buffer):  #120 (line in Coconut source)
                    _coconut_match_set_name_buffer = _coconut_match_temp_0  #120 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Buffer and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, _Buffer, '_Buffer', 2)  #120 (line in Coconut source)
                    if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[0] is None):  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                logs = _coconut_match_set_name_logs  #120 (line in Coconut source)
                buffer = _coconut_match_set_name_buffer  #120 (line in Coconut source)

                return (buffer, throwIO(_removed(logs)))  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("logs" not in _coconut_match_kwargs) and ("msg" not in _coconut_match_kwargs):  #121 (line in Coconut source)
                _coconut_match_set_name_logs = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[1]  #121 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _Buffer):  #121 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Buffer and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, _Buffer, '_Buffer', 2)  #121 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_output = _coconut_match_temp_3[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_waiting = _coconut_match_temp_3[1]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                logs = _coconut_match_set_name_logs  #121 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #121 (line in Coconut source)
                output = _coconut_match_set_name_output  #121 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #121 (line in Coconut source)
                if not waiting and len(msg) <= logs.size:  #121 (line in Coconut source)

                    return (_Buffer(output, msg), logs.flushSoon)  #122 (line in Coconut source)

                else:  #121 (line in Coconut source)
                    _coconut_match_check_0 = False  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("logs" not in _coconut_match_kwargs) and ("msg" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_logs = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[1]  #124 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Buffer):  #124 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Buffer and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, _Buffer, '_Buffer', 2)  #124 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_output = _coconut_match_temp_5[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_waiting = _coconut_match_temp_5[1]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                logs = _coconut_match_set_name_logs  #124 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #124 (line in Coconut source)
                output = _coconut_match_set_name_output  #124 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #124 (line in Coconut source)
                if len(waiting) + len(msg) <= logs.size:  #124 (line in Coconut source)

                    return (_Buffer(output, (_coconut_op_U3c_U3e)(waiting, msg)), _done)  #125 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut_match_check_0 = False  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("logs" not in _coconut_match_kwargs) and ("msg" not in _coconut_match_kwargs):  #126 (line in Coconut source)
                _coconut_match_set_name_logs = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[1]  #126 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Buffer):  #126 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Buffer and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, _Buffer, '_Buffer', 2)  #126 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_output = _coconut_match_temp_7[0]  #126 (line in Coconut source)
                        _coconut_match_set_name_waiting = _coconut_match_temp_7[1]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                logs = _coconut_match_set_name_logs  #126 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #126 (line in Coconut source)
                output = _coconut_match_set_name_output  #126 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #126 (line in Coconut source)
                if len(msg) <= logs.size:  #126 (line in Coconut source)

                    _write(output, waiting)  #127 (line in Coconut source)
                    return (_Buffer(output, msg), _done)  #128 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_0 = False  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("msg" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[1]  #129 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _Buffer):  #129 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is _Buffer and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, _Buffer, '_Buffer', 2)  #129 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_output = _coconut_match_temp_9[0]  #129 (line in Coconut source)
                        _coconut_match_set_name_waiting = _coconut_match_temp_9[1]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #129 (line in Coconut source)
                output = _coconut_match_set_name_output  #129 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #129 (line in Coconut source)

                _write(output, (_coconut_op_U3c_U3e)(waiting, msg))  #130 (line in Coconut source)
                return (_Buffer(output, _nothing_waiting), _done)  #131 (line in Coconut source)



        if _coconut_match_check_0 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pushed', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)




_done: IO[Unit] = IO.__pure__(())  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)
_nothing_waiting = LogStr(b"")  #135 (line in Coconut source)


def _flushed(buffer: _Buffer) -> (_coconut.typing.Tuple[_Buffer, Unit]):  #138 (line in Coconut source)
    if buffer.output is not None:  #139 (line in Coconut source)
        _write(buffer.output, buffer.waiting)  #140 (line in Coconut source)
    return (_Buffer(buffer.output, _nothing_waiting), ())  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flushed)  #138 (line in Coconut source)


def _replaced(open: _coconut.typing.Callable[[], _coconut.typing.Optional[_Output]], buffer: _Buffer) -> (_coconut.typing.Tuple[_Buffer, Unit]):  #144 (line in Coconut source)
    """Writes what's waiting, and goes on with another output."""  #145 (line in Coconut source)
    if buffer.output is None:  #146 (line in Coconut source)
        return (buffer, ())  #147 (line in Coconut source)
    output = open()  #148 (line in Coconut source)
    _write(buffer.output, buffer.waiting)  #149 (line in Coconut source)
    buffer.output.close()  #150 (line in Coconut source)
    return (_Buffer(output, _nothing_waiting), ())  #151 (line in Coconut source)


# Logger sets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #144 (line in Coconut source)


@do  #157 (line in Coconut source)
async def _new(size: BufSize, path: Maybe[str], open: _coconut.typing.Callable[[], _Output]) -> IO[LoggerSet]:  #158 (line in Coconut source)
    buffer = await newMVar(_Buffer(await IO(open), _nothing_waiting))  #159 (line in Coconut source)
    flush = modifyMVarMasked(buffer, lambda contents: IO(lambda: _flushed(contents)))  #160 (line in Coconut source)
    flush_soon = await mkDebounce(  #161 (line in Coconut source)
        DebounceSettings(flush, debounceThreadName="FastLogger's flushing"))  #162 (line in Coconut source)
    return pure(LoggerSet(path, max(1, size), buffer, flush_soon))  #164 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new)  #157 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def newFileLoggerSet(size: BufSize, path: str) -> IO[LoggerSet]:  #167 (line in Coconut source)
    """
    newFileLoggerSet :: BufSize -> FilePath -> IO LoggerSet
    -- adds to the file if there is one
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(_new)(size, Just(path), lambda: _open_file(path))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newFileLoggerSet)  #167 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def newFileLoggerSetN(size: BufSize, buffers: Maybe[int], path: str) -> IO[LoggerSet]:  #175 (line in Coconut source)
    """
    newFileLoggerSetN :: BufSize -> Maybe Int -> FilePath -> IO LoggerSet
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(newFileLoggerSet)(size, path)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newFileLoggerSetN)  #175 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def newStdoutLoggerSet(size: BufSize) -> IO[LoggerSet]:  #182 (line in Coconut source)
    """
    newStdoutLoggerSet :: BufSize -> IO LoggerSet
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(_new)(size, nothing, lambda: _stream_output(lambda: _sys.stdout))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newStdoutLoggerSet)  #182 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def newStdoutLoggerSetN(size: BufSize, buffers: Maybe[int]) -> IO[LoggerSet]:  #189 (line in Coconut source)
    """
    newStdoutLoggerSetN :: BufSize -> Maybe Int -> IO LoggerSet
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(newStdoutLoggerSet)(size)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newStdoutLoggerSetN)  #189 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def newStderrLoggerSet(size: BufSize) -> IO[LoggerSet]:  #196 (line in Coconut source)
    """
    newStderrLoggerSet :: BufSize -> IO LoggerSet
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(_new)(size, nothing, lambda: _stream_output(lambda: _sys.stderr))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newStderrLoggerSet)  #196 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def newStderrLoggerSetN(size: BufSize, buffers: Maybe[int]) -> IO[LoggerSet]:  #203 (line in Coconut source)
    """
    newStderrLoggerSetN :: BufSize -> Maybe Int -> IO LoggerSet
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(newStderrLoggerSet)(size)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newStderrLoggerSetN)  #203 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def newLoggerSet(size: BufSize, buffers: Maybe[int], path: Maybe[str]) -> IO[LoggerSet]:  #210 (line in Coconut source)
    """
    newLoggerSet :: BufSize -> Maybe Int -> Maybe FilePath -> IO LoggerSet
    -- to a file, or else to stdout
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(newStdoutLoggerSet(size), _coconut_partial(newFileLoggerSet, size), path)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newLoggerSet)  #210 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def newFDLoggerSet(  #218 (line in Coconut source)
    size: BufSize,  #219 (line in Coconut source)
    buffers: Maybe[int],  #220 (line in Coconut source)
    path: Maybe[str],  #221 (line in Coconut source)
    fd: int  #222 (line in Coconut source)
    ) -> IO[LoggerSet]:  #223 (line in Coconut source)
    """
    newFDLoggerSet :: BufSize -> Maybe Int -> Maybe FilePath -> FD -> IO LoggerSet
    -- to a file descriptor, which is closed at the end if there's a path
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(_new)(size, path, lambda: _fd_output(fd, (isinstance)(path, Just)))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newFDLoggerSet)  #218 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def pushLogStr(logs: LoggerSet, msg: T.Any) -> IO[Unit]:  #231 (line in Coconut source)
    """
    pushLogStr :: LoggerSet -> LogStr -> IO ()
    -- of anything that toLogStr takes
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_changing(logs, _coconut_partial(_pushed, logs, toLogStr(msg))), ident)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushLogStr)  #231 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _removed(logs: LoggerSet) -> BaseException:  #239 (line in Coconut source)
    return _coconut_tail_call_of(ioeSetErrorString)(  #240 (line in Coconut source)
        mkIOError(illegalOperationErrorType, "pushLogStr", nothing, logs.path),  #241 (line in Coconut source)
        "LoggerSet already removed")  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_removed)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def pushLogStrLn(logs: LoggerSet, msg: T.Any) -> IO[Unit]:  #246 (line in Coconut source)
    """
    pushLogStrLn :: LoggerSet -> LogStr -> IO ()
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(pushLogStr)(logs, (_coconut_op_U3c_U3e)(toLogStr(msg), "\n"))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushLogStrLn)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def flushLogStr(logs: LoggerSet) -> IO[Unit]:  #253 (line in Coconut source)
    """
    flushLogStr :: LoggerSet -> IO ()
    -- writes what's in the buffer
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(logs, _flushed)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushLogStr)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def renewLoggerSet(logs: LoggerSet) -> IO[Unit]:  #261 (line in Coconut source)
    """
    renewLoggerSet :: LoggerSet -> IO ()
    -- opens the file again, for when it has been renamed
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #266 (line in Coconut source)
        IO.__pure__(()),  #267 (line in Coconut source)
        lambda path: _changing(logs, _coconut_lambda_partial(_replaced, lambda: _open_file(path))),  #268 (line in Coconut source)
        logs.path)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renewLoggerSet)  #261 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def rmLoggerSet(logs: LoggerSet) -> IO[Unit]:  #273 (line in Coconut source)
    """
    rmLoggerSet :: LoggerSet -> IO ()
    -- writes what's in the buffer, and closes the file
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(logs, _coconut_lambda_partial(_replaced, lambda: None))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rmLoggerSet)  #273 (line in Coconut source)


def replaceLoggerSet(logs: LoggerSet, path: str) -> (_coconut.typing.Tuple[LoggerSet, Maybe[str]]):  #281 (line in Coconut source)
    """
    replaceLoggerSet :: LoggerSet -> FilePath -> (LoggerSet, Maybe FilePath)
    -- one with the same buffer that renewLoggerSet will open another file for, and the path of this one
    """  #285 (line in Coconut source)
    return (logs._replace(path=Just(path)), logs.path)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceLoggerSet)  #281 (line in Coconut source)


__all__ = [  #289 (line in Coconut source)
    "defaultBufSize",  #290 (line in Coconut source)
    "LoggerSet",  #291 (line in Coconut source)
    "newFileLoggerSet",  #292 (line in Coconut source)
    "newFileLoggerSetN",  #293 (line in Coconut source)
    "newStdoutLoggerSet",  #294 (line in Coconut source)
    "newStdoutLoggerSetN",  #295 (line in Coconut source)
    "newStderrLoggerSet",  #296 (line in Coconut source)
    "newStderrLoggerSetN",  #297 (line in Coconut source)
    "newLoggerSet",  #298 (line in Coconut source)
    "newFDLoggerSet",  #299 (line in Coconut source)
    "pushLogStr",  #300 (line in Coconut source)
    "pushLogStrLn",  #301 (line in Coconut source)
    "flushLogStr",  #302 (line in Coconut source)
    "renewLoggerSet",  #303 (line in Coconut source)
    "rmLoggerSet",  #304 (line in Coconut source)
    "replaceLoggerSet",  #305 (line in Coconut source)
    "BufSize"]  #306 (line in Coconut source)
