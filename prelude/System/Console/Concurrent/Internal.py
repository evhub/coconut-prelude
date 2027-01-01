#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7b1d2578

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/System/Console/Concurrent/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Concurrent.Internal (the concurrent-output package): who may
write to the console, and what's waiting to be written to it.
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



import codecs as _codecs  #6 (line in Coconut source)
import io as _io  #7 (line in Coconut source)
import locale as _locale  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.builder import Rope  #11 (line in Coconut source)
from prelude.base.classes import liftIO  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.classes import seqM  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.foldable import mapM_  #14 (line in Coconut source)
from prelude.base.foldable import traverse  #14 (line in Coconut source)
from prelude.base.instances import method  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.io import unIO  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Nothing  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import TVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import modifyTVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVarIO  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import swapTVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import writeTVar  #19 (line in Coconut source)
from prelude.Control.Exception import bracket  #27 (line in Coconut source)
from prelude.Control.Exception import mask_  #27 (line in Coconut source)
from prelude.Control.Exception import onException  #27 (line in Coconut source)
from prelude.Control.Exception import try_  #27 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket_  #28 (line in Coconut source)
from prelude.Control.Monad.Catch import finally_  #28 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #29 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #29 (line in Coconut source)
from prelude.Control.Monad.STM import check  #29 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #29 (line in Coconut source)
from prelude.System.Exit import ExitCode  #30 (line in Coconut source)
from prelude.System.IO import hClose  #31 (line in Coconut source)
from prelude.System.IO import hFlush  #31 (line in Coconut source)
from prelude.System.IO import hPutStr  #31 (line in Coconut source)
from prelude.System.IO import stderr  #31 (line in Coconut source)
from prelude.System.IO import stdout  #31 (line in Coconut source)
from prelude.System.Process import CreatePipe  #32 (line in Coconut source)
from prelude.System.Process import CreateProcess  #32 (line in Coconut source)
from prelude.System.Process import Inherit  #32 (line in Coconut source)
from prelude.System.Process import ProcessHandle  #32 (line in Coconut source)
from prelude.System.Process import StdStream  #32 (line in Coconut source)
from prelude.System.Process import createProcess  #32 (line in Coconut source)
from prelude.System.Process import waitForProcess  #32 (line in Coconut source)


# What's waiting:


class OutputBuffer(Rope):  #46 (line in Coconut source)
    """
    data OutputBuffer
    -- text that hasn't been written yet: a Monoid, whose build() is the text
    """  #50 (line in Coconut source)
    _empty = ""  #51 (line in Coconut source)


_nothing_yet = OutputBuffer("")  #54 (line in Coconut source)


class _coconut_union_StdHandle(_coconut.union_base):  #57 (line in Coconut source)
    """
    data StdHandle = StdOut | StdErr
    """  #60 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    if TYPE_CHECKING:  #57 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[StdOut], _coconut.typing.Type[StdErr]], ...]]'  #57 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StdHandle]]'  #57 (line in Coconut source)
    else:  #57 (line in Coconut source)
        _coconut_union_variants = ('StdOut', 'StdErr')  #57 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_StdHandle = _coconut.class_named(_coconut_py_str('StdHandle'))(_coconut_union_StdHandle)  #57 (line in Coconut source)
class StdOut(_coconut_union_StdHandle, _coconut.collections.namedtuple("StdOut", ()), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ()  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

class StdErr(_coconut_union_StdHandle, _coconut.collections.namedtuple("StdErr", ()), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ()  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)



#: whether someone is writing to the console
if TYPE_CHECKING:  #57 (line in Coconut source)
    StdHandle: _coconut.typing.TypeAlias = StdOut | StdErr  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    _coconut_union_StdHandle.__union_variants__ = (StdOut, StdErr)  #57 (line in Coconut source)
    _coconut_union_StdHandle.__union__ = _coconut_union_StdHandle  #57 (line in Coconut source)
    StdHandle = _coconut_union_StdHandle  #57 (line in Coconut source)

_locked: TVar[bool] = unIO(newTVarIO(False))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)

#: what's waiting for stdout and for stderr
_waiting_out: TVar[OutputBuffer] = unIO(newTVarIO(_nothing_yet))  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
_waiting_err: TVar[OutputBuffer] = unIO(newTVarIO(_nothing_yet))  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)

#: how many processes are running that have something to write, or might
_writers: TVar[int] = unIO(newTVarIO(0))  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)

if TYPE_CHECKING:  #75 (line in Coconut source)
    _Buffers = _coconut.TypeAliasType("_Buffers", '_coconut.typing.Sequence[(_coconut.typing.Tuple[StdHandle, TVar[OutputBuffer]])]')  # type: _coconut.typing.TypeAlias  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    _Buffers = _coconut_type_alias('_Buffers', '_coconut.typing.Sequence[(_coconut.typing.Tuple[StdHandle, TVar[OutputBuffer]])]', _coconut.globals())  #75 (line in Coconut source)


_buffers: _Buffers = [(StdOut(), _waiting_out), (StdErr(), _waiting_err)]  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)

#: Some text for each of them
if TYPE_CHECKING:  #80 (line in Coconut source)
    _Output = _coconut.TypeAliasType("_Output", '_coconut.typing.Sequence[(_coconut.typing.Tuple[StdHandle, OutputBuffer])]')  # type: _coconut.typing.TypeAlias  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    _Output = _coconut_type_alias('_Output', '_coconut.typing.Sequence[(_coconut.typing.Tuple[StdHandle, OutputBuffer])]', _coconut.globals())  #80 (line in Coconut source)



@_coconut_tco  #83 (line in Coconut source)
def _take_all(buffers: _Buffers) -> STM[_Output]:  #83 (line in Coconut source)
    """Everything that's in some buffers."""  #84 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(_take, buffers)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_all)  #83 (line in Coconut source)


@do  #88 (line in Coconut source)
@_coconut_lazy_annotated  #89 (line in Coconut source)
async def _take(  #89 (line in Coconut source)
    source: (_coconut.typing.Tuple[StdHandle, TVar[OutputBuffer]])  #90 (line in Coconut source)
    ) -> STM[(_coconut.typing.Tuple[StdHandle, OutputBuffer])]:  #91 (line in Coconut source)
    h, buffer = source  #92 (line in Coconut source)
    return pure((h, await swapTVar(buffer, _nothing_yet)))  #93 (line in Coconut source)



@_coconut_tco  #96 (line in Coconut source)
def _add(buffer: TVar[OutputBuffer], output: OutputBuffer) -> STM[Unit]:  #96 (line in Coconut source)
    return _coconut_tail_call_of(modifyTVar)(  #96 (line in Coconut source)
        buffer, _coconut.operator.methodcaller("__mappend__", output))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add)  #96 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def emitOutputBuffer(h: StdHandle, buffer: OutputBuffer) -> IO[Unit]:  #101 (line in Coconut source)
    """
    emitOutputBuffer :: StdHandle -> OutputBuffer -> IO ()
    -- writes it, which should be done with the lock; errors are ignored, such as
    --  if nothing reads the output any more
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(_emit)(h, buffer.build())  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emitOutputBuffer)  #101 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def _emit(h: StdHandle, text: str) -> IO[Unit]:  #110 (line in Coconut source)
    _coconut_where_handle_0 = stderr if (_coconut.isinstance)(h, StdErr) else stdout  #114 (line in Coconut source)


    if text:  #112 (line in Coconut source)
        return _coconut_tail_call_of(try_((seqM)(hPutStr(_coconut_where_handle_0, text), hFlush(_coconut_where_handle_0)), OSError).__fmap__)(const(()))  #111 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ())  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_emit)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _emit_all(output: _Output) -> IO[Unit]:  #117 (line in Coconut source)
    if TYPE_CHECKING:  #117 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(emitOutputBuffer(h, buffer)) for [h, buffer] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #118 (line in Coconut source)
    else:  #117 (line in Coconut source)
        @_coconut_tco  #117 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #117 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_match_set_name_h = _coconut.unmatched  #117 (line in Coconut source)
                _coconut_match_set_name_buffer = _coconut.unmatched  #117 (line in Coconut source)
                h = _coconut.unmatched  #118 (line in Coconut source)
                buffer = _coconut.unmatched  #118 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #117 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((h, buffer))', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #117 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #117 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((h, buffer))', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)
            _coconut_match_set_name_h = _coconut_match_temp_0[0]  #117 (line in Coconut source)
            _coconut_match_set_name_buffer = _coconut_match_temp_0[1]  #117 (line in Coconut source)
            if _coconut_match_kwargs:  #117 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((h, buffer))', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)
            h = _coconut_match_set_name_h  #117 (line in Coconut source)
            buffer = _coconut_match_set_name_buffer  #117 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #117 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((h, buffer))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)
            return _coconut_tail_call_of(emitOutputBuffer)(h, buffer)  #118 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)(  #117 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(emitOutputBuffer(h, buffer)) for [h, buffer] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), output)  #118 (line in Coconut source)


# The lock:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_emit_all)  #117 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _emit_taken(taken: Maybe[_Output]) -> IO[bool]:  #125 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #125 (line in Coconut source)
            if _coconut.isinstance(taken, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(taken, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #125 (line in Coconut source)
                pass  #125 (line in Coconut source)
            else:  #125 (line in Coconut source)
                _coconut.match_must_be_total(taken)  #125 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        if _coconut.isinstance(taken, Just):  #127 (line in Coconut source)
            output = _coconut.data_fields_tuple(_coconut.fields_of(Just)(taken))[0]  #127 (line in Coconut source)
            return _emit_all(output).__fmap__(const(True))  #127 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #128 (line in Coconut source)
        if _coconut.is_instance(taken, _coconut_case_instance_0):  #128 (line in Coconut source)
            return pure(False)  #128 (line in Coconut source)


        #: Takes the lock, and what was waiting for it, which has to be written first
        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('1 taken', {"taken": 'Maybe[_Output]', "return": 'IO[bool]'})  #125 (line in Coconut source)
    def _emit_taken(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #127 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_output = _coconut_match_temp_2[0]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_0 = True  #127 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #127 (line in Coconut source)
                        _coconut_match_check_0 = None  #127 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Just, 'Just', 1, ())  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                output = _coconut_match_set_name_output  #127 (line in Coconut source)

                return _coconut_tail_call_of(_emit_all(output).__fmap__)(const(True))  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #128 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #128 (line in Coconut source)
                        _coconut_match_check_0 = None  #128 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Nothing, 'Nothing', 0, ())  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)

                return _coconut_tail_call_of(pure)(False)  #128 (line in Coconut source)




        if not _coconut_match_check_0:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _emit_taken', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #125 (line in Coconut source)




_taking: STM[_Output] = (  #132 (line in Coconut source)
    (seqM)(  #135 (line in Coconut source)
    (seqM)(  #134 (line in Coconut source)
    readTVar(_locked).__bind__(lambda locked: check(not locked)),  #133 (line in Coconut source)
    writeTVar(_locked, True)),  #134 (line in Coconut source)
    _take_all(_buffers)))  #135 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)

#: takeOutputLock :: IO () -- waits for the lock
takeOutputLock: IO[Unit] = atomically(_taking).__bind__(_emit_all)  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)

#: tryTakeOutputLock :: IO Bool -- takes the lock if nobody else has it
tryTakeOutputLock: IO[bool] = atomically(  #142 (line in Coconut source)
    (orElse)(_taking.__fmap__(Just), pure(nothing))  #143 (line in Coconut source)
    ).__bind__(_emit_taken)  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)

#: dropOutputLock :: IO () -- writes what was waiting for the lock, and gives it up
dropOutputLock: IO[Unit] = (  #147 (line in Coconut source)
    (seqM)(atomically(  #149 (line in Coconut source)
    _take_all(_buffers)).__bind__(_emit_all),  #148 (line in Coconut source)
    atomically(writeTVar(_locked, False))))  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def lockOutput(m: T.Any) -> T.Any:  #153 (line in Coconut source)
    """
    lockOutput :: (MonadIO m, MonadMask m) => m a -> m a
    -- an action that's the only one to write to the console, in any way it likes:
    --  what others write meanwhile is shown when it's over
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(bracket_)(liftIO(takeOutputLock), liftIO(dropOutputLock), m)  #159 (line in Coconut source)


#: flushConcurrentOutput :: IO () -- waits for processes that write to the console, and for the lock
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lockOutput)  #153 (line in Coconut source)


flushConcurrentOutput: IO[Unit] = (  #163 (line in Coconut source)
    (seqM)(  #166 (line in Coconut source)
    (seqM)(  #165 (line in Coconut source)
    atomically(readTVar(_writers).__bind__(lambda n: check(n <= 0))),  #164 (line in Coconut source)
    takeOutputLock),  #165 (line in Coconut source)
    dropOutputLock))  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def withConcurrentOutput(m: T.Any) -> T.Any:  #170 (line in Coconut source)
    """
    withConcurrentOutput :: (MonadIO m, MonadMask m) => m a -> m a
    -- an action that uses outputConcurrent or createProcessConcurrent, so that
    --  everything has been written before it's over; displayConsoleRegions, of
    --  prelude.System.Console.Regions, does that by itself
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(finally_)(m, liftIO(flushConcurrentOutput))  #177 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConcurrentOutput)  #170 (line in Coconut source)


class Outputable(T.Protocol):  #183 (line in Coconut source)
    """
    class Outputable v where
        toOutput :: v -> Text
    -- implemented by the __toOutput__() method; strs are
    """  #188 (line in Coconut source)
    def __toOutput__(self) -> str:  #189 (line in Coconut source)
        ...  #189 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #189 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #189 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def toOutput(v: _coconut.typing.Union[str, Outputable]) -> str:  #192 (line in Coconut source)
    """
    toOutput :: Outputable v => v -> Text
    """  #195 (line in Coconut source)
    if (_coconut.isinstance)(v, str):  #196 (line in Coconut source)
        return v  #196 (line in Coconut source)
    return _coconut_tail_call_of(method(v, "__toOutput__"))()  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toOutput)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def outputConcurrent(v: _coconut.typing.Union[str, Outputable]) -> IO[Unit]:  #199 (line in Coconut source)
    """
    outputConcurrent :: Outputable v => v -> IO ()
    -- writes to stdout, all in one piece and without a newline; if someone else
    --  is writing, it doesn't wait, and v is shown after that. During
    --  displayConsoleRegions, it's shown above the regions, once its line ends
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(_output)(StdOut(), toOutput(v))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputConcurrent)  #199 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def errorConcurrent(v: _coconut.typing.Union[str, Outputable]) -> IO[Unit]:  #209 (line in Coconut source)
    """
    errorConcurrent :: Outputable v => v -> IO ()
    -- the same, to stderr
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(_output)(StdErr(), toOutput(v))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorConcurrent)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _output(h: StdHandle, text: str) -> IO[Unit]:  #217 (line in Coconut source)
    _coconut_where_queued_0: STM[Maybe[_Output]] = bufferOutputSTM(h, text).__fmap__(const(nothing))  #222 (line in Coconut source)


    return _coconut_tail_call_of(bracket)(  #217 (line in Coconut source)
        atomically((orElse)(_taking.__fmap__(Just), _coconut_where_queued_0)),  #218 (line in Coconut source)
        _drop_taken,  #219 (line in Coconut source)
        _coconut_partial(_write, h, text))  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_output)  #217 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def _drop_taken(taken: Maybe[_Output]) -> IO[Unit]:  #225 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #225 (line in Coconut source)
            if _coconut.isinstance(taken, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(taken, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #225 (line in Coconut source)
                pass  #225 (line in Coconut source)
            else:  #225 (line in Coconut source)
                _coconut.match_must_be_total(taken)  #225 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #228 (line in Coconut source)
        if _coconut.isinstance(taken, Just):  #227 (line in Coconut source)
            return dropOutputLock  #227 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #228 (line in Coconut source)
        if _coconut.is_instance(taken, _coconut_case_instance_1):  #228 (line in Coconut source)
            return pure(())  #228 (line in Coconut source)


        raise _coconut.NotImplementedError  #225 (line in Coconut source)
else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('1 taken', {"taken": 'Maybe[_Output]', "return": 'IO[Unit]'})  #225 (line in Coconut source)
    def _drop_taken(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        if not _coconut_match_check_1:  #227 (line in Coconut source)
            if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #227 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_1 = True  #227 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #227 (line in Coconut source)
                        _coconut_match_check_1 = None  #227 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_5, Just, 'Just', 1, ())  #227 (line in Coconut source)
            if _coconut_match_check_1:  #227 (line in Coconut source)

                return dropOutputLock  #227 (line in Coconut source)

        if not _coconut_match_check_1:  #228 (line in Coconut source)
            if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #228 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #228 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_1 = True  #228 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #228 (line in Coconut source)
                        _coconut_match_check_1 = None  #228 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Nothing, 'Nothing', 0, ())  #228 (line in Coconut source)
            if _coconut_match_check_1:  #228 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #228 (line in Coconut source)



        if not _coconut_match_check_1:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _drop_taken', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #225 (line in Coconut source)




if TYPE_CHECKING:  #231 (line in Coconut source)
    @_coconut_tco  #231 (line in Coconut source)
    def _write(h: StdHandle, text: str, taken: Maybe[_Output]) -> IO[Unit]:  #231 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #231 (line in Coconut source)
            if _coconut.isinstance(taken, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(taken, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #231 (line in Coconut source)
                pass  #231 (line in Coconut source)
            else:  #231 (line in Coconut source)
                _coconut.match_must_be_total(taken)  #231 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        if _coconut.isinstance(taken, Just):  #233 (line in Coconut source)
            output = _coconut.data_fields_tuple(_coconut.fields_of(Just)(taken))[0]  #233 (line in Coconut source)
            return (seqM)(_emit_all(output), _emit(h, text))  #233 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #234 (line in Coconut source)
        if _coconut.is_instance(taken, _coconut_case_instance_2):  #234 (line in Coconut source)
            return pure(())  #234 (line in Coconut source)


        raise _coconut.NotImplementedError  #231 (line in Coconut source)
else:  #231 (line in Coconut source)
    @_coconut_tco  #231 (line in Coconut source)
    @_coconut_match_params('3 h, text, taken', {"h": 'StdHandle', "text": 'str', "taken": 'Maybe[_Output]', "return": 'IO[Unit]'})  #231 (line in Coconut source)
    def _write(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #231 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #231 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #231 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #231 (line in Coconut source)
        if not _coconut_match_check_2:  #233 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("h" not in _coconut_match_kwargs) and ("text" not in _coconut_match_kwargs):  #233 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_args[0]  #233 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[1]  #233 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #233 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #233 (line in Coconut source)
                        _coconut_match_set_name_output = _coconut_match_temp_10[0]  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_2 = True  #233 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #233 (line in Coconut source)
                        _coconut_match_check_2 = None  #233 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #233 (line in Coconut source)
            if _coconut_match_check_2:  #233 (line in Coconut source)
                h = _coconut_match_set_name_h  #233 (line in Coconut source)
                text = _coconut_match_set_name_text  #233 (line in Coconut source)
                output = _coconut_match_set_name_output  #233 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(_emit_all(output), _emit(h, text))  #233 (line in Coconut source)

        if not _coconut_match_check_2:  #234 (line in Coconut source)
            if _coconut_match_args_len == 3:  #234 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #234 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_2 = True  #234 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #234 (line in Coconut source)
                        _coconut_match_check_2 = None  #234 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_11, Nothing, 'Nothing', 0, ())  #234 (line in Coconut source)
            if _coconut_match_check_2:  #234 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #234 (line in Coconut source)



        if not _coconut_match_check_2:  #231 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #231 (line in Coconut source)




if TYPE_CHECKING:  #237 (line in Coconut source)
    def _waiting_for(h: StdHandle) -> TVar[OutputBuffer]:  #237 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #237 (line in Coconut source)
            if _coconut.isinstance(h, StdOut) or _coconut.isinstance(h, StdErr):  #237 (line in Coconut source)
                pass  #237 (line in Coconut source)
            else:  #237 (line in Coconut source)
                _coconut.match_must_be_total(h)  #237 (line in Coconut source)
        if _coconut.isinstance(h, StdOut):  #239 (line in Coconut source)
            return _waiting_out  #239 (line in Coconut source)
        if _coconut.isinstance(h, StdErr):  #240 (line in Coconut source)
            return _waiting_err  #240 (line in Coconut source)


        raise _coconut.NotImplementedError  #237 (line in Coconut source)
else:  #237 (line in Coconut source)
    @_coconut_match_params('1 h', {"h": 'StdHandle', "return": 'TVar[OutputBuffer]'})  #237 (line in Coconut source)
    def _waiting_for(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #237 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #237 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #237 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #237 (line in Coconut source)
        if not _coconut_match_check_3:  #239 (line in Coconut source)
            if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, StdOut):  #239 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is StdOut and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, StdOut, 'StdOut', 0)  #239 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_3 = True  #239 (line in Coconut source)
            if _coconut_match_check_3:  #239 (line in Coconut source)

                return _waiting_out  #239 (line in Coconut source)

        if not _coconut_match_check_3:  #240 (line in Coconut source)
            if _coconut_match_args_len == 1:  #240 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, StdErr):  #240 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is StdErr and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, StdErr, 'StdErr', 0)  #240 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #240 (line in Coconut source)
                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                            _coconut_match_check_3 = True  #240 (line in Coconut source)
            if _coconut_match_check_3:  #240 (line in Coconut source)

                return _waiting_err  #240 (line in Coconut source)



        if _coconut_match_check_3 is False:  #237 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _waiting_for', _coconut_match_args, _coconut_match_kwargs)  #237 (line in Coconut source)




@_coconut_tco  #243 (line in Coconut source)
def bufferOutputSTM(h: StdHandle, v: _coconut.typing.Union[str, Outputable]) -> STM[Unit]:  #243 (line in Coconut source)
    """
    bufferOutputSTM :: Outputable v => StdHandle -> v -> STM ()
    -- something to write later
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(_add)(_waiting_for(h), OutputBuffer(toOutput(v)))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bufferOutputSTM)  #243 (line in Coconut source)


if TYPE_CHECKING:  #251 (line in Coconut source)
    _Selector = _coconut.TypeAliasType("_Selector", '_coconut.typing.Callable[[OutputBuffer], (_coconut.typing.Tuple[OutputBuffer, OutputBuffer])]')  # type: _coconut.typing.TypeAlias  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    _Selector = _coconut_type_alias('_Selector', '_coconut.typing.Callable[[OutputBuffer], (_coconut.typing.Tuple[OutputBuffer, OutputBuffer])]', _coconut.globals())  #251 (line in Coconut source)



@_coconut_tco  #254 (line in Coconut source)
def outputBufferWaiterSTM(selector: _Selector) -> STM[(_coconut.typing.Tuple[StdHandle, OutputBuffer])]:  #254 (line in Coconut source)
    """
    outputBufferWaiterSTM :: (OutputBuffer -> (OutputBuffer, OutputBuffer)) -> STM (StdHandle, OutputBuffer)
    -- waits for something to write, and takes the first of the two parts that the
    --  function splits it into, for emitOutputBuffer
    """  #259 (line in Coconut source)
    _coconut_where_selected_0 = _coconut_partial(_selected, selector)  #261 (line in Coconut source)


    return _coconut_tail_call_of((orElse))(_coconut_where_selected_0(StdOut()), _coconut_where_selected_0(StdErr()))  #260 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputBufferWaiterSTM)  #254 (line in Coconut source)


@do  #264 (line in Coconut source)
@_coconut_lazy_annotated  #265 (line in Coconut source)
async def _selected(  #265 (line in Coconut source)
    selector: _Selector,  #266 (line in Coconut source)
    h: StdHandle  #267 (line in Coconut source)
    ) -> STM[(_coconut.typing.Tuple[StdHandle, OutputBuffer])]:  #268 (line in Coconut source)
    output, rest = await readTVar(_waiting_for(h)).__fmap__(selector)  #269 (line in Coconut source)
    await check(output.build() != "")  #270 (line in Coconut source)
    await writeTVar(_waiting_for(h), rest)  #271 (line in Coconut source)
    return pure((h, output))  #272 (line in Coconut source)



def waitAnyBuffer(buffer: OutputBuffer) -> (_coconut.typing.Tuple[OutputBuffer, OutputBuffer]):  #275 (line in Coconut source)
    """
    waitAnyBuffer :: OutputBuffer -> (OutputBuffer, OutputBuffer)
    -- all of it, for outputBufferWaiterSTM
    """  #279 (line in Coconut source)
    return (buffer, _nothing_yet)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyBuffer)  #275 (line in Coconut source)


def waitCompleteLines(buffer: OutputBuffer) -> (_coconut.typing.Tuple[OutputBuffer, OutputBuffer]):  #283 (line in Coconut source)
    """
    waitCompleteLines :: OutputBuffer -> (OutputBuffer, OutputBuffer)
    -- only whole lines
    """  #287 (line in Coconut source)
    _coconut_where_lines_0, _coconut_where_newline_0, _coconut_where_rest_0 = buffer.build().rpartition("\n")  #289 (line in Coconut source)


    # Processes:


    return (OutputBuffer(_coconut_where_lines_0 + _coconut_where_newline_0), OutputBuffer(_coconut_where_rest_0))  #288 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCompleteLines)  #283 (line in Coconut source)


if TYPE_CHECKING:  #295 (line in Coconut source)
    ConcurrentProcessHandle = _coconut.TypeAliasType("ConcurrentProcessHandle", 'ProcessHandle')  # type: _coconut.typing.TypeAlias  #295 (line in Coconut source)
else:  #295 (line in Coconut source)
    ConcurrentProcessHandle = _coconut_type_alias('ConcurrentProcessHandle', 'ProcessHandle', _coconut.globals())  #295 (line in Coconut source)


if TYPE_CHECKING:  #297 (line in Coconut source)
    _Created = _coconut.TypeAliasType("_Created", '(_coconut.typing.Tuple[Maybe[T.Any], Maybe[T.Any], Maybe[T.Any], ProcessHandle])')  # type: _coconut.typing.TypeAlias  #297 (line in Coconut source)
else:  #297 (line in Coconut source)
    _Created = _coconut_type_alias('_Created', '(_coconut.typing.Tuple[Maybe[T.Any], Maybe[T.Any], Maybe[T.Any], ProcessHandle])', _coconut.globals())  #297 (line in Coconut source)



@_coconut_tco  #300 (line in Coconut source)
def waitForProcessConcurrent(h: ProcessHandle) -> IO[ExitCode]:  #300 (line in Coconut source)
    """
    waitForProcessConcurrent :: ConcurrentProcessHandle -> IO ExitCode
    -- the same as waitForProcess
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(waitForProcess)(h)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitForProcessConcurrent)  #300 (line in Coconut source)


def _will_output(stream: StdStream) -> bool:  #308 (line in Coconut source)
    return (isinstance)(stream, Inherit)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_will_output)  #308 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _in_background(io: IO[T.Any]) -> IO[Unit]:  #311 (line in Coconut source)
    return _coconut_tail_call_of(async_(io).__fmap__)(const(()))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_background)  #311 (line in Coconut source)


@do  #314 (line in Coconut source)
@_coconut_lazy_annotated  #315 (line in Coconut source)
async def _create_silent(p: CreateProcess) -> IO[_Created]:  #315 (line in Coconut source)
    created = await createProcess(p)  #316 (line in Coconut source)
    await _in_background(waitForProcess(created[3]))  #317 (line in Coconut source)
    return pure(created)  #318 (line in Coconut source)



@_coconut_tco  #321 (line in Coconut source)
def createProcessConcurrent(p: CreateProcess) -> IO[_Created]:  #321 (line in Coconut source)
    """
    createProcessConcurrent :: CreateProcess -> IO (Maybe Handle, Maybe Handle, Maybe Handle, ProcessHandle)
    -- starts a process that doesn't write to the console at the same time as
    --  others: if someone else is writing, its output is shown after that
    """  #326 (line in Coconut source)
    if _will_output(p.std_out) or _will_output(p.std_err):  #331 (line in Coconut source)
        return _coconut_tail_call_of(mask_)(  #327 (line in Coconut source)
            tryTakeOutputLock.__bind__(  #328 (line in Coconut source)
                lambda taken: _in_foreground(p) if taken else _buffered(p)))  #329 (line in Coconut source)
    return _coconut_tail_call_of(_create_silent)(p)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createProcessConcurrent)  #321 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def createProcessForeground(p: CreateProcess) -> IO[_Created]:  #334 (line in Coconut source)
    """
    createProcessForeground :: CreateProcess -> IO (Maybe Handle, Maybe Handle, Maybe Handle, ProcessHandle)
    -- waits until nobody is writing, and starts a process that has the console
    --  until it ends, such as an editor
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(mask_)((seqM)(takeOutputLock, _in_foreground(p)))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createProcessForeground)  #334 (line in Coconut source)


_one_more: IO[Unit] = atomically(modifyTVar(_writers, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #343 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #343 (line in Coconut source)
_one_less: IO[Unit] = atomically(modifyTVar(_writers, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ()))))  #344 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #344 (line in Coconut source)


@do  #347 (line in Coconut source)
@_coconut_lazy_annotated  #348 (line in Coconut source)
async def _in_foreground(p: CreateProcess) -> IO[_Created]:  #348 (line in Coconut source)
    """Starts a process that writes to the console itself, which is locked until it ends."""  #349 (line in Coconut source)
    created = await ((onException)(createProcess(p), dropOutputLock))  #350 (line in Coconut source)
    await _one_more  #351 (line in Coconut source)
    await _in_background(  #352 (line in Coconut source)
        finally_(waitForProcess(created[3]), (seqM)(_one_less, dropOutputLock)))  #353 (line in Coconut source)
    return pure(created)  #355 (line in Coconut source)



@do  #358 (line in Coconut source)
@_coconut_lazy_annotated  #359 (line in Coconut source)
async def _buffered(p: CreateProcess) -> IO[_Created]:  #359 (line in Coconut source)
    """Starts a process whose output goes to buffers of its own, until the console is free."""  #360 (line in Coconut source)
    await _one_more  #361 (line in Coconut source)
    stdin_h, stdout_h, stderr_h, h = await (  #362 (line in Coconut source)
        (onException)(  #366 (line in Coconut source)
        createProcess(  #363 (line in Coconut source)
            p._replace(std_out=_piped(p.std_out), std_err=_piped(p.std_err))),  #364 (line in Coconut source)
        _one_less))  #366 (line in Coconut source)
    await _in_background(waitForProcess(h))  #368 (line in Coconut source)
    out = await _drained(StdOut(), stdout_h if _will_output(p.std_out) else nothing)  #369 (line in Coconut source)
    err = await _drained(StdErr(), stderr_h if _will_output(p.std_err) else nothing)  #370 (line in Coconut source)
    await _in_background(finally_(_written([out, err]), _one_less))  #371 (line in Coconut source)
    return pure((  #372 (line in Coconut source)
        stdin_h,  #373 (line in Coconut source)
        nothing if _will_output(p.std_out) else stdout_h,  #374 (line in Coconut source)
        nothing if _will_output(p.std_err) else stderr_h,  #375 (line in Coconut source)
        h))  #376 (line in Coconut source)



@_coconut_tco  #380 (line in Coconut source)
def _piped(stream: StdStream) -> StdStream:  #380 (line in Coconut source)
    if _will_output(stream):  #381 (line in Coconut source)
        return _coconut_tail_call_of(CreatePipe)()  #381 (line in Coconut source)
    return stream  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_piped)  #380 (line in Coconut source)


class _Drain(_coconut.NamedTuple("_Drain", [("h", 'StdHandle'), ("buffer", 'TVar[OutputBuffer]'), ("ended", 'TVar[bool]')])):  #385 (line in Coconut source)
    """What a process has written to a pipe, and whether that's all of it."""  #386 (line in Coconut source)


    __slots__ = ()  #385 (line in Coconut source)
    _coconut_is_data = True  #385 (line in Coconut source)
    __match_args__ = ('h', 'buffer', 'ended')  #385 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #385 (line in Coconut source)
    def __eq__(self, other):  #385 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #385 (line in Coconut source)
    def __hash__(self):  #385 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #385 (line in Coconut source)
    if not TYPE_CHECKING:  #385 (line in Coconut source)
        h: StdHandle  #385 (line in Coconut source)
        buffer: TVar[OutputBuffer]  #385 (line in Coconut source)
        ended: TVar[bool]  #385 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #385 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #385 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #385 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #385 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #385 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (h, buffer, ended,) = _coconut.data_field_getters(3)  #385 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #385 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('h', 'buffer', 'ended'))  #385 (line in Coconut source)

@do  #389 (line in Coconut source)
@_coconut_lazy_annotated  #390 (line in Coconut source)
async def _drained(h: StdHandle, pipe: Maybe[T.Any]) -> IO[_Drain]:  #390 (line in Coconut source)
    """Starts a thread that reads a pipe."""  #391 (line in Coconut source)
    buffer = await newTVarIO(_nothing_yet)  #392 (line in Coconut source)
    ended = await newTVarIO(False)  #393 (line in Coconut source)
    end = atomically(writeTVar(ended, True))  #394 (line in Coconut source)
    await (  #395 (line in Coconut source)
        _in_background(  #396 (line in Coconut source)
            finally_((seqM)(_read_all(pipe.x, _decoder(), buffer), hClose(pipe.x)), end))  #397 (line in Coconut source)
        if (isinstance)(pipe, Just)  #399 (line in Coconut source)
        else end)  #400 (line in Coconut source)
    return pure(_Drain(h, buffer, ended))  #402 (line in Coconut source)



@_coconut_tco  #405 (line in Coconut source)
def _decoder() -> _io.IncrementalNewlineDecoder:  #405 (line in Coconut source)
    return _coconut_tail_call_of(_io.IncrementalNewlineDecoder)(  #405 (line in Coconut source)
        _codecs.getincrementaldecoder(_locale.getpreferredencoding(False))("replace"), True)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoder)  #405 (line in Coconut source)


@do  #410 (line in Coconut source)
@_coconut_lazy_annotated  #411 (line in Coconut source)
async def _read_all(  #411 (line in Coconut source)
    pipe: T.Any,  #412 (line in Coconut source)
    decoder: _io.IncrementalNewlineDecoder,  #413 (line in Coconut source)
    buffer: TVar[OutputBuffer]  #414 (line in Coconut source)
    ) -> IO[Unit]:  #415 (line in Coconut source)
    data = await IO(lambda: pipe.buffer.read1(65536))  #416 (line in Coconut source)
    text = decoder.decode(data, final=not data)  #417 (line in Coconut source)
    await atomically(_add(buffer, OutputBuffer(text)))  #418 (line in Coconut source)
    return _read_all(pipe, decoder, buffer) if data else pure(())  #419 (line in Coconut source)



@do  #422 (line in Coconut source)
@_coconut_lazy_annotated  #423 (line in Coconut source)
async def _all_ended(drains: _coconut.typing.Sequence[_Drain]) -> STM[bool]:  #423 (line in Coconut source)
    ended = await traverse(lambda d: readTVar(d.ended), drains)  #424 (line in Coconut source)
    return pure(all(ended))  #425 (line in Coconut source)



@_coconut_tco  #428 (line in Coconut source)
def _written(drains: _coconut.typing.Sequence[_Drain]) -> IO[Unit]:  #428 (line in Coconut source)
    """
    Writes what a process writes, from when the console is free; if the process has ended
    before that, its output waits with everyone else's.
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #433 (line in Coconut source)
        atomically((orElse)(_taking.__fmap__(Just), _handed_over(drains))),  #434 (line in Coconut source)
        _drop_taken,  #435 (line in Coconut source)
        _coconut_partial(_copied, drains))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #428 (line in Coconut source)


@do  #440 (line in Coconut source)
@_coconut_lazy_annotated  #441 (line in Coconut source)
async def _handed_over(drains: _coconut.typing.Sequence[_Drain]) -> STM[Maybe[_Output]]:  #441 (line in Coconut source)
    await _all_ended(drains).__bind__(check)  #442 (line in Coconut source)
    await mapM_(  #443 (line in Coconut source)
        lambda d: readTVar(d.buffer).__bind__(_coconut_partial(_add, _waiting_for(d.h))), drains)  #444 (line in Coconut source)
    return pure(nothing)  #446 (line in Coconut source)



if TYPE_CHECKING:  #449 (line in Coconut source)
    @_coconut_tco  #449 (line in Coconut source)
    def _copied(drains: _coconut.typing.Sequence[_Drain], taken: Maybe[_Output]) -> IO[Unit]:  #449 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #449 (line in Coconut source)
            if _coconut.isinstance(taken, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(taken, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #449 (line in Coconut source)
                pass  #449 (line in Coconut source)
            else:  #449 (line in Coconut source)
                _coconut.match_must_be_total(taken)  #449 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #451 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #452 (line in Coconut source)
        if _coconut.isinstance(taken, Just):  #451 (line in Coconut source)
            output = _coconut.data_fields_tuple(_coconut.fields_of(Just)(taken))[0]  #451 (line in Coconut source)
            return (seqM)(_emit_all(output), _copy(drains))  #451 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #452 (line in Coconut source)
        if _coconut.is_instance(taken, _coconut_case_instance_3):  #452 (line in Coconut source)
            return pure(())  #452 (line in Coconut source)


        raise _coconut.NotImplementedError  #449 (line in Coconut source)
else:  #449 (line in Coconut source)
    @_coconut_tco  #449 (line in Coconut source)
    @_coconut_match_params('2 drains, taken', {"drains": '_coconut.typing.Sequence[_Drain]', "taken": 'Maybe[_Output]', "return": 'IO[Unit]'})  #449 (line in Coconut source)
    def _copied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #449 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #449 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #449 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #449 (line in Coconut source)
        if not _coconut_match_check_4:  #451 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("drains" not in _coconut_match_kwargs):  #451 (line in Coconut source)
                _coconut_match_set_name_drains = _coconut_match_args[0]  #451 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #451 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #451 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #451 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #451 (line in Coconut source)
                        _coconut_match_set_name_output = _coconut_match_temp_18[0]  #451 (line in Coconut source)
                        if not _coconut_match_kwargs:  #451 (line in Coconut source)
                            _coconut_match_check_4 = True  #451 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #451 (line in Coconut source)
                        _coconut_match_check_4 = None  #451 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #451 (line in Coconut source)
            if _coconut_match_check_4:  #451 (line in Coconut source)
                drains = _coconut_match_set_name_drains  #451 (line in Coconut source)
                output = _coconut_match_set_name_output  #451 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(_emit_all(output), _copy(drains))  #451 (line in Coconut source)

        if not _coconut_match_check_4:  #452 (line in Coconut source)
            if _coconut_match_args_len == 2:  #452 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #452 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #452 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #452 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #452 (line in Coconut source)
                        if not _coconut_match_kwargs:  #452 (line in Coconut source)
                            _coconut_match_check_4 = True  #452 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #452 (line in Coconut source)
                        _coconut_match_check_4 = None  #452 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_19, Nothing, 'Nothing', 0, ())  #452 (line in Coconut source)
            if _coconut_match_check_4:  #452 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #452 (line in Coconut source)



        if not _coconut_match_check_4:  #449 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _copied', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #449 (line in Coconut source)




@do  #455 (line in Coconut source)
@_coconut_lazy_annotated  #456 (line in Coconut source)
async def _copy(drains: _coconut.typing.Sequence[_Drain]) -> IO[Unit]:  #456 (line in Coconut source)
    output, ended = await atomically(_next_output(drains))  #457 (line in Coconut source)
    await _emit_all(output)  #458 (line in Coconut source)
    return pure(()) if ended else _copy(drains)  #459 (line in Coconut source)



@do  #462 (line in Coconut source)
@_coconut_lazy_annotated  #463 (line in Coconut source)
async def _next_output(drains: _coconut.typing.Sequence[_Drain]) -> STM[(_coconut.typing.Tuple[_Output, bool])]:  #463 (line in Coconut source)
    """What's new, and whether it's the last of it."""  #464 (line in Coconut source)
    output = await _take_all([(d.h, d.buffer) for d in drains])  #465 (line in Coconut source)
    ended = await _all_ended(drains)  #466 (line in Coconut source)
    await check(ended or any((buffer.build() for _, buffer in output)))  #467 (line in Coconut source)
    return pure((output, ended))  #468 (line in Coconut source)



__all__ = [  #471 (line in Coconut source)
    "bufferOutputSTM",  #472 (line in Coconut source)
    "ConcurrentProcessHandle",  #473 (line in Coconut source)
    "createProcessConcurrent",  #474 (line in Coconut source)
    "createProcessForeground",  #475 (line in Coconut source)
    "dropOutputLock",  #476 (line in Coconut source)
    "emitOutputBuffer",  #477 (line in Coconut source)
    "errorConcurrent",  #478 (line in Coconut source)
    "flushConcurrentOutput",  #479 (line in Coconut source)
    "lockOutput",  #480 (line in Coconut source)
    "Outputable",  #481 (line in Coconut source)
    "OutputBuffer",  #482 (line in Coconut source)
    "outputBufferWaiterSTM",  #483 (line in Coconut source)
    "outputConcurrent",  #484 (line in Coconut source)
    "StdErr",  #485 (line in Coconut source)
    "StdHandle",  #486 (line in Coconut source)
    "StdOut",  #487 (line in Coconut source)
    "takeOutputLock",  #488 (line in Coconut source)
    "toOutput",  #489 (line in Coconut source)
    "tryTakeOutputLock",  #490 (line in Coconut source)
    "waitAnyBuffer",  #491 (line in Coconut source)
    "waitCompleteLines",  #492 (line in Coconut source)
    "waitForProcessConcurrent",  #493 (line in Coconut source)
    "withConcurrentOutput"]  #494 (line in Coconut source)
