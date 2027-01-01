#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x885dfa13

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from prelude.base.windows import open_appending  #27 (line in Coconut source)
from prelude.base.types import Just  #28 (line in Coconut source)
from prelude.base.types import Maybe  #28 (line in Coconut source)
from prelude.base.types import Unit  #28 (line in Coconut source)
from prelude.base.types import maybe  #28 (line in Coconut source)
from prelude.base.types import nothing  #28 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVarMasked  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #29 (line in Coconut source)
from prelude.Control.Debounce import DebounceSettings  #30 (line in Coconut source)
from prelude.Control.Debounce import mkDebounce  #30 (line in Coconut source)
from prelude.Control.Exception import throwIO  #31 (line in Coconut source)
from prelude.System.IO.Error import illegalOperationErrorType  #32 (line in Coconut source)
from prelude.System.IO.Error import ioeSetErrorString  #32 (line in Coconut source)
from prelude.System.IO.Error import mkIOError  #32 (line in Coconut source)
from prelude.System.Log.FastLogger.LogStr import LogStr  #37 (line in Coconut source)
from prelude.System.Log.FastLogger.LogStr import toLogStr  #37 (line in Coconut source)


#: type BufSize = Int
#: -- in bytes
if TYPE_CHECKING:  #42 (line in Coconut source)
    BufSize = _coconut.TypeAliasType("BufSize", 'int')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    BufSize = _coconut_type_alias('BufSize', 'int', _coconut.globals())  #42 (line in Coconut source)


#: defaultBufSize :: BufSize
defaultBufSize = 4096  #45 (line in Coconut source)


class _Output(_coconut.NamedTuple("_Output", [("write", '_coconut.typing.Callable[[bytes], T.Any]'), ("close", '_coconut.typing.Callable[[], T.Any]')])):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('write', 'close')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        write: _coconut.typing.Callable[[bytes], T.Any]  #48 (line in Coconut source)
        close: _coconut.typing.Callable[[], T.Any]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (write, close,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('write', 'close'))  #48 (line in Coconut source)


class _Buffer(_coconut.NamedTuple("_Buffer", [("output", '_coconut.typing.Optional[_Output]'), ("waiting", 'LogStr')])):  #51 (line in Coconut source)
    """Where to write, unless it's closed, and what's waiting for that."""  #52 (line in Coconut source)


    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('output', 'waiting')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        output: _coconut.typing.Optional[_Output]  #51 (line in Coconut source)
        waiting: LogStr  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (output, waiting,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('output', 'waiting'))  #51 (line in Coconut source)

class LoggerSet(_coconut.NamedTuple("LoggerSet", [("path", 'Maybe[str]'), ("size", 'BufSize'), ("buffer", 'MVar[_Buffer]'), ("flushSoon", 'IO[Unit]')])):  #55 (line in Coconut source)
    """
    data LoggerSet
    """  #63 (line in Coconut source)

    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('path', 'size', 'buffer', 'flushSoon')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        path: Maybe[str]  #55 (line in Coconut source)
        size: BufSize  #55 (line in Coconut source)
        buffer: MVar[_Buffer]  #55 (line in Coconut source)
        flushSoon: IO[Unit]  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, size, buffer, flushSoon,) = _coconut.data_field_getters(4)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

    def __repr__(self) -> str:  #65 (line in Coconut source)
        return f"<LoggerSet {maybe('', repr, self.path)}>"  #65 (line in Coconut source)


    # Outputs:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'size', 'buffer', 'flushSoon'))  #65 (line in Coconut source)

def _write_all(fd: int, text: bytes) -> None:  #71 (line in Coconut source)
    written = _os.write(fd, text)  #72 (line in Coconut source)
    if written < len(text):  #73 (line in Coconut source)
        _write_all(fd, text[written:])  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_all)  #71 (line in Coconut source)


def _fd_output(fd: int, close: bool) -> _Output:  #77 (line in Coconut source)
    return _Output(  #77 (line in Coconut source)
        _coconut_partial(_write_all, fd), lambda: _os.close(fd) if close else None)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fd_output)  #77 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _open_file(path: str) -> _Output:  #82 (line in Coconut source)
    return _coconut_tail_call_of(_fd_output)(open_appending(path), True)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_file)  #82 (line in Coconut source)


def _stream_output(stream: _coconut.typing.Callable[[], T.Any]) -> _Output:  #86 (line in Coconut source)
    """sys.stdout or sys.stderr, after whatever else has been written to it."""  #87 (line in Coconut source)

    def write(text: bytes) -> None:  #89 (line in Coconut source)
        stream().write(text.decode(errors="replace"))  #90 (line in Coconut source)
        stream().flush()  #91 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write, None, lambda: {"bytes": lambda: bytes})  #89 (line in Coconut source)


    return _Output(write, lambda: None)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_output)  #86 (line in Coconut source)


def _write(output: _Output, text: LogStr) -> None:  #96 (line in Coconut source)
    try:  #97 (line in Coconut source)
        if text:  #98 (line in Coconut source)
            output.write(text.build())  #99 (line in Coconut source)
    except (OSError, ValueError):  #100 (line in Coconut source)
        pass  #101 (line in Coconut source)


# Buffers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #96 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def _changing(logs: LoggerSet, change: _coconut.typing.Callable[[_Buffer], (_coconut.typing.Tuple[_Buffer, _coconut_typevar_A_0])]) -> IO[_coconut_typevar_A_0]:  #107 (line in Coconut source)
    return _coconut_tail_call_of(modifyMVarMasked)(logs.buffer, lambda buffer: IO(lambda: change(buffer)))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changing)  #107 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    def _pushed(logs: LoggerSet, msg: LogStr, buffer: _Buffer) -> (_coconut.typing.Tuple[_Buffer, IO[Unit]]):  #111 (line in Coconut source)
        """The buffer with a message in it, and what to do next."""  #111 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #111 (line in Coconut source)
            if _coconut.isinstance(buffer, _Buffer):  #111 (line in Coconut source)
                pass  #111 (line in Coconut source)
            else:  #111 (line in Coconut source)
                _coconut.match_must_be_total(buffer)  #111 (line in Coconut source)
        if _coconut.isinstance(buffer, _Buffer) and buffer.output is None and _coconut.bool():  #114 (line in Coconut source)
            _coconut_case_buffer_0 = buffer  #114 (line in Coconut source)
            return (_coconut_case_buffer_0, throwIO(_removed(logs)))  #114 (line in Coconut source)
        if _coconut.isinstance(buffer, _Buffer):  #115 (line in Coconut source)
            _coconut_case_output_0 = _coconut_sentinel  #115 (line in Coconut source)
            _coconut_case_waiting_0 = buffer.waiting  #115 (line in Coconut source)
            if not _coconut_case_waiting_0 and len(msg) <= logs.size:  #115 (line in Coconut source)
                return (_Buffer(_coconut_case_output_0, msg), logs.flushSoon)  #116 (line in Coconut source)
        # (what was there already is going to be flushed soon, and this along with it)
        if _coconut.isinstance(buffer, _Buffer):  #118 (line in Coconut source)
            _coconut_case_output_1 = _coconut_case_waiting_1 = _coconut_sentinel  #118 (line in Coconut source)
            if len(_coconut_case_waiting_1) + len(msg) <= logs.size:  #118 (line in Coconut source)
                return (_Buffer(_coconut_case_output_1, (_coconut_op_U3c_U3e)(_coconut_case_waiting_1, msg)), _done)  #119 (line in Coconut source)
        if _coconut.isinstance(buffer, _Buffer):  #120 (line in Coconut source)
            _coconut_case_output_2 = _coconut_case_waiting_2 = _coconut_sentinel  #120 (line in Coconut source)
            if len(msg) <= logs.size:  #120 (line in Coconut source)
                _write(_coconut_case_output_2, _coconut_case_waiting_2)  #121 (line in Coconut source)
                return (_Buffer(_coconut_case_output_2, msg), _done)  #122 (line in Coconut source)
        if _coconut.isinstance(buffer, _Buffer):  #123 (line in Coconut source)
            _coconut_case_output_3 = _coconut_case_waiting_3 = _coconut_sentinel  #123 (line in Coconut source)
            _write(_coconut_case_output_3, (_coconut_op_U3c_U3e)(_coconut_case_waiting_3, msg))  #124 (line in Coconut source)
            return (_Buffer(_coconut_case_output_3, _nothing_waiting), _done)  #125 (line in Coconut source)


        raise _coconut.NotImplementedError  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_match_params('0 logs, msg, buffer', {"logs": 'LoggerSet', "msg": 'LogStr', "buffer": '_Buffer', "return": '(_coconut.typing.Tuple[_Buffer, IO[Unit]])'})  #111 (line in Coconut source)
    def _pushed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        """The buffer with a message in it, and what to do next."""  #111 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #111 (line in Coconut source)
        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("logs" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("buffer" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_set_name_logs = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("buffer")  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Buffer):  #114 (line in Coconut source)
                    _coconut_match_set_name_buffer = _coconut_match_temp_0  #114 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Buffer and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, _Buffer, '_Buffer', 2)  #114 (line in Coconut source)
                    if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[0] is None):  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                logs = _coconut_match_set_name_logs  #114 (line in Coconut source)
                buffer = _coconut_match_set_name_buffer  #114 (line in Coconut source)

                return (buffer, throwIO(_removed(logs)))  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if not TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], _Buffer)) if _coconut_match_args_len == 3 else False  #115 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("logs" not in _coconut_match_kwargs) and ("msg" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                    _coconut_match_set_name_logs = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[1]  #115 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2]  #115 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, _Buffer)):  #115 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Buffer and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, _Buffer, '_Buffer', 2)  #115 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #115 (line in Coconut source)
                            _coconut_match_set_name_output = _coconut_match_temp_3[0]  #115 (line in Coconut source)
                            _coconut_match_set_name_waiting = _coconut_match_temp_3[1]  #115 (line in Coconut source)
                            if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                _coconut_match_check_0 = True  #115 (line in Coconut source)
                if _coconut_match_check_0:  #115 (line in Coconut source)
                    logs = _coconut_match_set_name_logs  #115 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #115 (line in Coconut source)
                    output = _coconut_match_set_name_output  #115 (line in Coconut source)
                    waiting = _coconut_match_set_name_waiting  #115 (line in Coconut source)
                    if not waiting and len(msg) <= logs.size:  #115 (line in Coconut source)

                        return (_Buffer(output, msg), logs.flushSoon)  #116 (line in Coconut source)

                    else:  #115 (line in Coconut source)
                        _coconut_match_check_0 = False  #115 (line in Coconut source)
                        if not TYPE_CHECKING:  #115 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], _Buffer)) if _coconut_match_args_len == 3 else False  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #118 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("logs" not in _coconut_match_kwargs) and ("msg" not in _coconut_match_kwargs):  #118 (line in Coconut source)
                    _coconut_match_set_name_logs = _coconut_match_args[0]  #118 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[1]  #118 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2]  #118 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, _Buffer)):  #118 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Buffer and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, _Buffer, '_Buffer', 2)  #118 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #118 (line in Coconut source)
                            _coconut_match_set_name_output = _coconut_match_temp_5[0]  #118 (line in Coconut source)
                            _coconut_match_set_name_waiting = _coconut_match_temp_5[1]  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_0 = True  #118 (line in Coconut source)
                if _coconut_match_check_0:  #118 (line in Coconut source)
                    logs = _coconut_match_set_name_logs  #118 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #118 (line in Coconut source)
                    output = _coconut_match_set_name_output  #118 (line in Coconut source)
                    waiting = _coconut_match_set_name_waiting  #118 (line in Coconut source)
                    if len(waiting) + len(msg) <= logs.size:  #118 (line in Coconut source)

                        return (_Buffer(output, (_coconut_op_U3c_U3e)(waiting, msg)), _done)  #119 (line in Coconut source)
                    else:  #118 (line in Coconut source)
                        _coconut_match_check_0 = False  #118 (line in Coconut source)
                        if not TYPE_CHECKING:  #118 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], _Buffer)) if _coconut_match_args_len == 3 else False  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #120 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("logs" not in _coconut_match_kwargs) and ("msg" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                    _coconut_match_set_name_logs = _coconut_match_args[0]  #120 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[1]  #120 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #120 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, _Buffer)):  #120 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Buffer and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, _Buffer, '_Buffer', 2)  #120 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #120 (line in Coconut source)
                            _coconut_match_set_name_output = _coconut_match_temp_7[0]  #120 (line in Coconut source)
                            _coconut_match_set_name_waiting = _coconut_match_temp_7[1]  #120 (line in Coconut source)
                            if not _coconut_match_kwargs:  #120 (line in Coconut source)
                                _coconut_match_check_0 = True  #120 (line in Coconut source)
                if _coconut_match_check_0:  #120 (line in Coconut source)
                    logs = _coconut_match_set_name_logs  #120 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #120 (line in Coconut source)
                    output = _coconut_match_set_name_output  #120 (line in Coconut source)
                    waiting = _coconut_match_set_name_waiting  #120 (line in Coconut source)
                    if len(msg) <= logs.size:  #120 (line in Coconut source)

                        _write(output, waiting)  #121 (line in Coconut source)
                        return (_Buffer(output, msg), _done)  #122 (line in Coconut source)
                    else:  #120 (line in Coconut source)
                        _coconut_match_check_0 = False  #120 (line in Coconut source)
                        if not TYPE_CHECKING:  #120 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], _Buffer)) if _coconut_match_args_len == 3 else False  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #123 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("msg" not in _coconut_match_kwargs):  #123 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[1]  #123 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #123 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, _Buffer)):  #123 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is _Buffer and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, _Buffer, '_Buffer', 2)  #123 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #123 (line in Coconut source)
                            _coconut_match_set_name_output = _coconut_match_temp_9[0]  #123 (line in Coconut source)
                            _coconut_match_set_name_waiting = _coconut_match_temp_9[1]  #123 (line in Coconut source)
                            if not _coconut_match_kwargs:  #123 (line in Coconut source)
                                _coconut_match_check_0 = True  #123 (line in Coconut source)
                if _coconut_match_check_0:  #123 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #123 (line in Coconut source)
                    output = _coconut_match_set_name_output  #123 (line in Coconut source)
                    waiting = _coconut_match_set_name_waiting  #123 (line in Coconut source)

                    _write(output, (_coconut_op_U3c_U3e)(waiting, msg))  #124 (line in Coconut source)
                    return (_Buffer(output, _nothing_waiting), _done)  #125 (line in Coconut source)



        if _coconut_match_check_0 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pushed', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)




_done: IO[Unit] = IO.__pure__(())  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)
_nothing_waiting = LogStr(b"")  #129 (line in Coconut source)


def _flushed(buffer: _Buffer) -> (_coconut.typing.Tuple[_Buffer, Unit]):  #132 (line in Coconut source)
    if buffer.output is not None:  #133 (line in Coconut source)
        _write(buffer.output, buffer.waiting)  #134 (line in Coconut source)
    return (_Buffer(buffer.output, _nothing_waiting), ())  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flushed)  #132 (line in Coconut source)


def _replaced(open: _coconut.typing.Callable[[], _coconut.typing.Optional[_Output]], buffer: _Buffer) -> (_coconut.typing.Tuple[_Buffer, Unit]):  #138 (line in Coconut source)
    """Writes what's waiting, and goes on with another output."""  #139 (line in Coconut source)
    if buffer.output is None:  #140 (line in Coconut source)
        return (buffer, ())  #141 (line in Coconut source)
    output = open()  #142 (line in Coconut source)
    _write(buffer.output, buffer.waiting)  #143 (line in Coconut source)
    buffer.output.close()  #144 (line in Coconut source)
    return (_Buffer(output, _nothing_waiting), ())  #145 (line in Coconut source)


# Logger sets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #138 (line in Coconut source)


@do  #151 (line in Coconut source)
@_coconut_lazy_annotated  #152 (line in Coconut source)
async def _new(size: BufSize, path: Maybe[str], open: _coconut.typing.Callable[[], _Output]) -> IO[LoggerSet]:  #152 (line in Coconut source)
    buffer = await newMVar(_Buffer(await IO(open), _nothing_waiting))  #153 (line in Coconut source)
    flush = modifyMVarMasked(buffer, lambda contents: IO(lambda: _flushed(contents)))  #154 (line in Coconut source)
    flush_soon = await mkDebounce(  #155 (line in Coconut source)
        DebounceSettings(flush, debounceThreadName="FastLogger's flushing"))  #156 (line in Coconut source)
    return pure(LoggerSet(path, max(1, size), buffer, flush_soon))  #158 (line in Coconut source)



@_coconut_tco  #161 (line in Coconut source)
def newFileLoggerSet(size: BufSize, path: str) -> IO[LoggerSet]:  #161 (line in Coconut source)
    """
    newFileLoggerSet :: BufSize -> FilePath -> IO LoggerSet
    -- adds to the file if there is one
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(_new)(size, Just(path), lambda: _open_file(path))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newFileLoggerSet)  #161 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def newFileLoggerSetN(size: BufSize, buffers: Maybe[int], path: str) -> IO[LoggerSet]:  #169 (line in Coconut source)
    """
    newFileLoggerSetN :: BufSize -> Maybe Int -> FilePath -> IO LoggerSet
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(newFileLoggerSet)(size, path)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newFileLoggerSetN)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def newStdoutLoggerSet(size: BufSize) -> IO[LoggerSet]:  #176 (line in Coconut source)
    """
    newStdoutLoggerSet :: BufSize -> IO LoggerSet
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(_new)(size, nothing, lambda: _stream_output(lambda: _sys.stdout))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newStdoutLoggerSet)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def newStdoutLoggerSetN(size: BufSize, buffers: Maybe[int]) -> IO[LoggerSet]:  #183 (line in Coconut source)
    """
    newStdoutLoggerSetN :: BufSize -> Maybe Int -> IO LoggerSet
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(newStdoutLoggerSet)(size)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newStdoutLoggerSetN)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def newStderrLoggerSet(size: BufSize) -> IO[LoggerSet]:  #190 (line in Coconut source)
    """
    newStderrLoggerSet :: BufSize -> IO LoggerSet
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(_new)(size, nothing, lambda: _stream_output(lambda: _sys.stderr))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newStderrLoggerSet)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def newStderrLoggerSetN(size: BufSize, buffers: Maybe[int]) -> IO[LoggerSet]:  #197 (line in Coconut source)
    """
    newStderrLoggerSetN :: BufSize -> Maybe Int -> IO LoggerSet
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(newStderrLoggerSet)(size)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newStderrLoggerSetN)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def newLoggerSet(size: BufSize, buffers: Maybe[int], path: Maybe[str]) -> IO[LoggerSet]:  #204 (line in Coconut source)
    """
    newLoggerSet :: BufSize -> Maybe Int -> Maybe FilePath -> IO LoggerSet
    -- to a file, or else to stdout
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(newStdoutLoggerSet(size), _coconut_partial(newFileLoggerSet, size), path)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newLoggerSet)  #204 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def newFDLoggerSet(  #212 (line in Coconut source)
    size: BufSize,  #213 (line in Coconut source)
    buffers: Maybe[int],  #214 (line in Coconut source)
    path: Maybe[str],  #215 (line in Coconut source)
    fd: int  #216 (line in Coconut source)
    ) -> IO[LoggerSet]:  #217 (line in Coconut source)
    """
    newFDLoggerSet :: BufSize -> Maybe Int -> Maybe FilePath -> FD -> IO LoggerSet
    -- to a file descriptor, which is closed at the end if there's a path
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(_new)(size, path, lambda: _fd_output(fd, (isinstance)(path, Just)))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newFDLoggerSet)  #212 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def pushLogStr(logs: LoggerSet, msg: T.Any) -> IO[Unit]:  #225 (line in Coconut source)
    """
    pushLogStr :: LoggerSet -> LogStr -> IO ()
    -- of anything that toLogStr takes
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_changing(logs, _coconut_partial(_pushed, logs, toLogStr(msg))), ident)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushLogStr)  #225 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _removed(logs: LoggerSet) -> BaseException:  #233 (line in Coconut source)
    return _coconut_tail_call_of(ioeSetErrorString)(  #234 (line in Coconut source)
        mkIOError(illegalOperationErrorType, "pushLogStr", nothing, logs.path),  #235 (line in Coconut source)
        "LoggerSet already removed")  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_removed)  #233 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def pushLogStrLn(logs: LoggerSet, msg: T.Any) -> IO[Unit]:  #240 (line in Coconut source)
    """
    pushLogStrLn :: LoggerSet -> LogStr -> IO ()
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(pushLogStr)(logs, (_coconut_op_U3c_U3e)(toLogStr(msg), "\n"))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushLogStrLn)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def flushLogStr(logs: LoggerSet) -> IO[Unit]:  #247 (line in Coconut source)
    """
    flushLogStr :: LoggerSet -> IO ()
    -- writes what's in the buffer
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(logs, _flushed)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushLogStr)  #247 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def renewLoggerSet(logs: LoggerSet) -> IO[Unit]:  #255 (line in Coconut source)
    """
    renewLoggerSet :: LoggerSet -> IO ()
    -- opens the file again, for when it has been renamed
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #260 (line in Coconut source)
        IO.__pure__(()),  #261 (line in Coconut source)
        lambda path: _changing(logs, _coconut_lambda_partial(_replaced, lambda: _open_file(path))),  #262 (line in Coconut source)
        logs.path)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renewLoggerSet)  #255 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def rmLoggerSet(logs: LoggerSet) -> IO[Unit]:  #267 (line in Coconut source)
    """
    rmLoggerSet :: LoggerSet -> IO ()
    -- writes what's in the buffer, and closes the file
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(logs, _coconut_lambda_partial(_replaced, lambda: None))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rmLoggerSet)  #267 (line in Coconut source)


def replaceLoggerSet(logs: LoggerSet, path: str) -> (_coconut.typing.Tuple[LoggerSet, Maybe[str]]):  #275 (line in Coconut source)
    """
    replaceLoggerSet :: LoggerSet -> FilePath -> (LoggerSet, Maybe FilePath)
    -- one with the same buffer that renewLoggerSet will open another file for, and the path of this one
    """  #279 (line in Coconut source)
    return (logs._replace(path=Just(path)), logs.path)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceLoggerSet)  #275 (line in Coconut source)


__all__ = [  #283 (line in Coconut source)
    "defaultBufSize",  #284 (line in Coconut source)
    "LoggerSet",  #285 (line in Coconut source)
    "newFileLoggerSet",  #286 (line in Coconut source)
    "newFileLoggerSetN",  #287 (line in Coconut source)
    "newStdoutLoggerSet",  #288 (line in Coconut source)
    "newStdoutLoggerSetN",  #289 (line in Coconut source)
    "newStderrLoggerSet",  #290 (line in Coconut source)
    "newStderrLoggerSetN",  #291 (line in Coconut source)
    "newLoggerSet",  #292 (line in Coconut source)
    "newFDLoggerSet",  #293 (line in Coconut source)
    "pushLogStr",  #294 (line in Coconut source)
    "pushLogStrLn",  #295 (line in Coconut source)
    "flushLogStr",  #296 (line in Coconut source)
    "renewLoggerSet",  #297 (line in Coconut source)
    "rmLoggerSet",  #298 (line in Coconut source)
    "replaceLoggerSet",  #299 (line in Coconut source)
    "BufSize"]  #300 (line in Coconut source)
