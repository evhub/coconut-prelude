#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x53369b58

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/System/IO/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO: the IO monad, file handles, and input/output.

Handles are Python file objects; stdin, stdout, and stderr always refer
to the current sys.stdin, sys.stdout, and sys.stderr.

A pipe can't be rewound, so isEOF, hLookAhead, and hReady may have to read
a character ahead of one; the functions here and in the Prelude then return
that character first. Read a pipe with either those or Python's own methods,
not with both.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)
import importlib as _importlib  #14 (line in Coconut source)
import locale as _locale  #15 (line in Coconut source)
import os as _os  #16 (line in Coconut source)
import select as _select  #17 (line in Coconut source)
import tempfile as _tempfile  #18 (line in Coconut source)

from prelude.base.io import IO  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import asIO  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import unIO  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import runIO  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import fixIO  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import putStr  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import putChar  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import putStrLn  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import print  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import getChar  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import getLine  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import getContents  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import interact  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import readIO  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import readLn  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import FilePath  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import readFile  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import writeFile  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import appendFile  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import IOError  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import ioError  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import userError  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import stdin  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import stdout  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import stderr  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import _StdHandle  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import _ahead  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import _file  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import _read_all  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import _read_char  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import _read_line  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import _throw_eof  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.io import _write  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.show import show  #55 (line in Coconut source)
from prelude.base.ioerror import _make  #56 (line in Coconut source)
from prelude.base.ioerror import IOErrorType  #56 (line in Coconut source)
from prelude.base.ioerror import InvalidArgument  #56 (line in Coconut source)
from prelude.base.ioerror import UnsupportedOperation  #56 (line in Coconut source)
from prelude.base.types import Unit  #57 (line in Coconut source)
from prelude.base.types import Maybe  #57 (line in Coconut source)
from prelude.base.types import Just  #57 (line in Coconut source)
from prelude.base.types import nothing  #57 (line in Coconut source)
from prelude.Control.Exception import bracket  #58 (line in Coconut source)


Handle = T.IO  #61 (line in Coconut source)


class _coconut_union_IOMode(_coconut.union_base):  #64 (line in Coconut source)
    """
    data IOMode = ReadMode | WriteMode | AppendMode | ReadWriteMode
    """  #67 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    if TYPE_CHECKING:  #64 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ReadMode], _coconut.typing.Type[WriteMode], _coconut.typing.Type[AppendMode], _coconut.typing.Type[ReadWriteMode]], ...]]'  #64 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IOMode]]'  #64 (line in Coconut source)
    else:  #64 (line in Coconut source)
        _coconut_union_variants = ('ReadMode', 'WriteMode', 'AppendMode', 'ReadWriteMode')  #64 (line in Coconut source)
_coconut.class_named(_coconut_py_str('IOMode'))(_coconut_union_IOMode)  #64 (line in Coconut source)
class ReadMode(_coconut_union_IOMode, _coconut.collections.namedtuple("ReadMode", ()), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ()  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

class WriteMode(_coconut_union_IOMode, _coconut.collections.namedtuple("WriteMode", ()), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ()  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

class AppendMode(_coconut_union_IOMode, _coconut.collections.namedtuple("AppendMode", ()), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ()  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

class ReadWriteMode(_coconut_union_IOMode, _coconut.collections.namedtuple("ReadWriteMode", ()), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ()  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)



if TYPE_CHECKING:  #64 (line in Coconut source)
    IOMode = ReadMode | WriteMode | AppendMode | ReadWriteMode  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    _coconut_union_IOMode.__union_variants__ = (ReadMode, WriteMode, AppendMode, ReadWriteMode)  #64 (line in Coconut source)
    _coconut_union_IOMode.__union__ = _coconut_union_IOMode  #64 (line in Coconut source)
    IOMode = _coconut_union_IOMode  #64 (line in Coconut source)

class _coconut_union_BufferMode(_coconut.union_base):  #74 (line in Coconut source)
    """
    data BufferMode = NoBuffering | LineBuffering | BlockBuffering (Maybe Int)
    """  #77 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoBuffering], _coconut.typing.Type[LineBuffering], _coconut.typing.Type[BlockBuffering]], ...]]'  #74 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BufferMode]]'  #74 (line in Coconut source)
    else:  #74 (line in Coconut source)
        _coconut_union_variants = ('NoBuffering', 'LineBuffering', 'BlockBuffering')  #74 (line in Coconut source)
_coconut.class_named(_coconut_py_str('BufferMode'))(_coconut_union_BufferMode)  #74 (line in Coconut source)
class NoBuffering(_coconut_union_BufferMode, _coconut.collections.namedtuple("NoBuffering", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

class LineBuffering(_coconut_union_BufferMode, _coconut.collections.namedtuple("LineBuffering", ()), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ()  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)

class BlockBuffering(_coconut_union_BufferMode, _coconut.typing.NamedTuple("BlockBuffering", [("size", 'Maybe[int]')]), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('size',)  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        size: Maybe[int]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #80 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    BufferMode = NoBuffering | LineBuffering | BlockBuffering  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _coconut_union_BufferMode.__union_variants__ = (NoBuffering, LineBuffering, BlockBuffering)  #74 (line in Coconut source)
    _coconut_union_BufferMode.__union__ = _coconut_union_BufferMode  #74 (line in Coconut source)
    BufferMode = _coconut_union_BufferMode  #74 (line in Coconut source)

if TYPE_CHECKING:  #83 (line in Coconut source)
    def _python_mode(mode: IOMode) -> str:  #83 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #83 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(mode: IOMode) -> None:  #83 (line in Coconut source)
        if _coconut.isinstance(mode, ReadMode) or _coconut.isinstance(mode, WriteMode) or _coconut.isinstance(mode, AppendMode) or _coconut.isinstance(mode, ReadWriteMode):  #83 (line in Coconut source)
            pass  #83 (line in Coconut source)
        else:  #83 (line in Coconut source)
            _coconut.match_must_be_total(mode)  #83 (line in Coconut source)

else:  #83 (line in Coconut source)
    @_coconut_match_params('1 mode', {"mode": 'IOMode', "return": 'str'})  #83 (line in Coconut source)
    def _python_mode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #83 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ReadMode):  #85 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is ReadMode and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, ReadMode, 'ReadMode', 0)  #85 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)

                return "r"  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, WriteMode):  #86 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is WriteMode and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, WriteMode, 'WriteMode', 0)  #86 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)

                return "w"  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, AppendMode):  #87 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is AppendMode and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, AppendMode, 'AppendMode', 0)  #87 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)

                return "a"  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ReadWriteMode):  #88 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ReadWriteMode and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, ReadWriteMode, 'ReadWriteMode', 0)  #88 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)

                return "r+"  #88 (line in Coconut source)


# Opening and closing files:



        if _coconut_match_check_0 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _python_mode:', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




@_coconut_tco  #94 (line in Coconut source)
def _open_creating(path: str, flags: int) -> int:  #94 (line in Coconut source)
    return _coconut_tail_call_of(_os.open)(path, flags | _os.O_CREAT, 0o666)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_creating)  #94 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def _open(path: str, mode: IOMode, kind: str="") -> T.Any:  #97 (line in Coconut source)
    """Opens a file, which any mode but ReadMode creates if there isn't one."""  #98 (line in Coconut source)
    return _coconut_tail_call_of(open)(  #99 (line in Coconut source)
        path,  #100 (line in Coconut source)
        _python_mode(mode) + kind,  #101 (line in Coconut source)
        opener=_open_creating if mode == ReadWriteMode() else None)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #97 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def openFile(path: str, mode: IOMode) -> IO[T.Any]:  #106 (line in Coconut source)
    """
    openFile :: FilePath -> IOMode -> IO Handle
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open(path, mode))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openFile)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def openBinaryFile(path: str, mode: IOMode) -> IO[T.Any]:  #113 (line in Coconut source)
    """
    openBinaryFile :: FilePath -> IOMode -> IO Handle
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open(path, mode, "b"))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryFile)  #113 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def withBinaryFile(path: str, mode: IOMode, func: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_R_0]]) -> IO[_coconut_typevar_R_0]:  #120 (line in Coconut source)
    """
    withBinaryFile :: FilePath -> IOMode -> (Handle -> IO r) -> IO r
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(openBinaryFile(path, mode), hClose, func)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBinaryFile)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def hClose(handle: T.Any) -> IO[Unit]:  #127 (line in Coconut source)
    """
    hClose :: Handle -> IO ()
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: handle.close() or ())  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClose)  #127 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def withFile(path: str, mode: IOMode, func: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_R_1]]) -> IO[_coconut_typevar_R_1]:  #134 (line in Coconut source)
    """
    withFile :: FilePath -> IOMode -> (Handle -> IO r) -> IO r
    -- the handle is closed when func's action finishes (or raises)
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(openFile(path, mode), hClose, func)  #139 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFile)  #134 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _io_error(t: IOErrorType, location: str, description: str, handle: T.Any=None) -> OSError:  #145 (line in Coconut source)
    return _coconut_tail_call_of(_make)(t, location, description, handle, None)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_io_error)  #145 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def hGetLine(handle: T.Any) -> IO[str]:  #149 (line in Coconut source)
    """
    hGetLine :: Handle -> IO String
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_line(handle, "hGetLine"))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetLine)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def hGetContents(handle: T.Any) -> IO[str]:  #156 (line in Coconut source)
    """
    hGetContents :: Handle -> IO String
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_all(handle, "hGetContents"))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetContents)  #156 (line in Coconut source)


hGetContents_ = hGetContents  #163 (line in Coconut source)
getContents_ = getContents  #164 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def hGetChar(handle: T.Any) -> IO[str]:  #167 (line in Coconut source)
    """
    hGetChar :: Handle -> IO Char
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_char(handle, "hGetChar"))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetChar)  #167 (line in Coconut source)


if TYPE_CHECKING:  #174 (line in Coconut source)
    def _peek_char(file: T.Any) -> T.Any:  #174 (line in Coconut source)
        """The next character (or byte) of file, or "" at its end, leaving it to be read."""  #174 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #174 (line in Coconut source)
else:  #174 (line in Coconut source)
    @_coconut_match_params('0 file', {"file": 'T.Any', "return": 'T.Any'})  #174 (line in Coconut source)
    def _peek_char(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)
        """The next character (or byte) of file, or "" at its end, leaving it to be read."""  #174 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #174 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #174 (line in Coconut source)
        if not _coconut_match_check_1:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #177 (line in Coconut source)
                file = _coconut_sentinel  #177 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #177 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_8  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_1 = True  #177 (line in Coconut source)
            if _coconut_match_check_1:  #177 (line in Coconut source)
                file = _coconut_match_set_name_file  #177 (line in Coconut source)
                if file.seekable():  #177 (line in Coconut source)

                    pos = file.tell()  #178 (line in Coconut source)
                    c = file.read(1)  #179 (line in Coconut source)
                    file.seek(pos)  #180 (line in Coconut source)
                    return c  #181 (line in Coconut source)
                else:  #177 (line in Coconut source)
                    _coconut_match_check_1 = False  #177 (line in Coconut source)

        if not _coconut_match_check_1:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #182 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #182 (line in Coconut source)
                file = _coconut_sentinel  #182 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #182 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_9  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_1 = True  #182 (line in Coconut source)
            if _coconut_match_check_1:  #182 (line in Coconut source)
                file = _coconut_match_set_name_file  #182 (line in Coconut source)
                if _ahead.get(file):  #182 (line in Coconut source)

                    return _ahead[file]  #182 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_1 = False  #182 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #183 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #183 (line in Coconut source)
                file = _coconut_sentinel  #183 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #183 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_10  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                file = _coconut_match_set_name_file  #183 (line in Coconut source)
                if (hasattr)(file, "peek"):  #183 (line in Coconut source)
# (as long as no text has been decoded from the pipe, its bytes can stay in its buffer)
                    return (bytes)(_coconut_iter_getitem(file.peek(1), _coconut.slice(None, 1)))  #183 (line in Coconut source)

                else:  #183 (line in Coconut source)
                    _coconut_match_check_1 = False  #183 (line in Coconut source)

        if not _coconut_match_check_1:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #185 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #185 (line in Coconut source)
                file = _coconut_sentinel  #185 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #185 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_11  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_1 = True  #185 (line in Coconut source)
            if _coconut_match_check_1:  #185 (line in Coconut source)
                file = _coconut_match_set_name_file  #185 (line in Coconut source)
                if file not in _ahead and not file.buffer.peek(1):  #185 (line in Coconut source)

                    return ""  #185 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut_match_check_1 = False  #185 (line in Coconut source)

        if not _coconut_match_check_1:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #186 (line in Coconut source)
            if TYPE_CHECKING:  #186 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #186 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #186 (line in Coconut source)
                file = _coconut_sentinel  #186 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #186 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_12  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_1 = True  #186 (line in Coconut source)
            if _coconut_match_check_1:  #186 (line in Coconut source)
                file = _coconut_match_set_name_file  #186 (line in Coconut source)

                c = file.read(1)  #187 (line in Coconut source)
                _ahead[file] = c  # NOQA (the lookahead of a file is part of its position)  #188 (line in Coconut source)
                return c  #189 (line in Coconut source)



        if _coconut_match_check_1 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _peek_char:', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)




if TYPE_CHECKING:  #192 (line in Coconut source)
    def _is_eof(file: T.Any) -> bool:  #192 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #192 (line in Coconut source)
else:  #192 (line in Coconut source)
    @_coconut_match_params('0 file', {"file": 'T.Any', "return": 'bool'})  #192 (line in Coconut source)
    def _is_eof(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #192 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #192 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #192 (line in Coconut source)

        if TYPE_CHECKING:  #192 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #192 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #192 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #192 (line in Coconut source)
        if not _coconut_match_check_2:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #194 (line in Coconut source)
                file = _coconut_sentinel  #194 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #194 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_13  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_2 = True  #194 (line in Coconut source)
            if _coconut_match_check_2:  #194 (line in Coconut source)
                file = _coconut_match_set_name_file  #194 (line in Coconut source)
                if not file.seekable() and (hasattr)(file, "buffer") and file not in _ahead:  #194 (line in Coconut source)

                    return not file.buffer.peek(1)  #194 (line in Coconut source)
                else:  #194 (line in Coconut source)
                    _coconut_match_check_2 = False  #194 (line in Coconut source)

        if not _coconut_match_check_2:  #195 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #195 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #195 (line in Coconut source)
                file = _coconut_sentinel  #195 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #195 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_14  #195 (line in Coconut source)
                if not _coconut_match_kwargs:  #195 (line in Coconut source)
                    _coconut_match_check_2 = True  #195 (line in Coconut source)
            if _coconut_match_check_2:  #195 (line in Coconut source)
                file = _coconut_match_set_name_file  #195 (line in Coconut source)

                return not _peek_char(file)  #195 (line in Coconut source)



        if _coconut_match_check_2 is False:  #192 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_eof:', _coconut_match_args, _coconut_match_kwargs)  #192 (line in Coconut source)




@_coconut_tco  #198 (line in Coconut source)
def hIsEOF(handle: T.Any) -> IO[bool]:  #198 (line in Coconut source)
    """
    hIsEOF :: Handle -> IO Bool
    -- waits for input if there is none yet, as in Haskell
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _is_eof(_file(handle, "hIsEOF")))  #203 (line in Coconut source)


#: isEOF :: IO Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsEOF)  #198 (line in Coconut source)


isEOF: IO[bool] = hIsEOF(stdin)  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def hLookAhead(handle: T.Any) -> IO[str]:  #210 (line in Coconut source)
    """
    hLookAhead :: Handle -> IO Char
    -- the next character, without reading it
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _peek_char(_file(handle, "hLookAhead")) or _throw_eof("hLookAhead", handle))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hLookAhead)  #210 (line in Coconut source)


def _probe(file: T.Any) -> bool:  #218 (line in Coconut source)
    """Whether a pipe has input that's already been read into its buffers, which select can't see."""  #219 (line in Coconut source)
    _os.set_blocking(file.fileno(), False)  #220 (line in Coconut source)
    try:  #221 (line in Coconut source)
        return bool(_peek_char(file))  #222 (line in Coconut source)
    finally:  #223 (line in Coconut source)
        _os.set_blocking(file.fileno(), True)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_probe)  #218 (line in Coconut source)


def _selects(file: T.Any, timeout: _coconut.typing.Optional[float]) -> bool:  #227 (line in Coconut source)
    return bool(_select.select([file.fileno(),], [], [], timeout)[0])  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_selects)  #227 (line in Coconut source)


def _wait_for_input(handle: T.Any, timeout: _coconut.typing.Optional[float]) -> bool:  #230 (line in Coconut source)
    file = _file(handle, "hWaitForInput")  #231 (line in Coconut source)
    if (  #232 (line in Coconut source)
        not file.seekable()  #233 (line in Coconut source)
        and not _ahead.get(file)  #234 (line in Coconut source)
        and not _selects(file, 0)  #235 (line in Coconut source)
        and not _probe(file)  #236 (line in Coconut source)
        and not _selects(file, timeout)):  #237 (line in Coconut source)
        return False  #239 (line in Coconut source)
    if _is_eof(file):  #240 (line in Coconut source)
        _throw_eof("hWaitForInput", handle)  #241 (line in Coconut source)
    return True  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_input)  #230 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def hWaitForInput(handle: T.Any, millis: int) -> IO[bool]:  #245 (line in Coconut source)
    """
    hWaitForInput :: Handle -> Int -> IO Bool
    -- waits up to millis milliseconds (or forever, if it's negative) for
    --  input, and returns whether there is any; raises an EOF error at the
    --  end of the input
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _wait_for_input(handle, None if millis < 0 else millis / 1000))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hWaitForInput)  #245 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def hReady(handle: T.Any) -> IO[bool]:  #255 (line in Coconut source)
    """
    hReady :: Handle -> IO Bool
    -- whether there's input that can be read without waiting
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(hWaitForInput)(handle, 0)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hReady)  #255 (line in Coconut source)


readFile_ = readFile  #263 (line in Coconut source)


# Writing:


@_coconut_tco  #269 (line in Coconut source)
def hPutStr(handle: T.Any, s: str) -> IO[Unit]:  #269 (line in Coconut source)
    """
    hPutStr :: Handle -> String -> IO ()
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(handle, s, "hPutStr"))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStr)  #269 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def hPutStrLn(handle: T.Any, s: str) -> IO[Unit]:  #276 (line in Coconut source)
    """
    hPutStrLn :: Handle -> String -> IO ()
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(handle, s + "\n")  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStrLn)  #276 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def hPutChar(handle: T.Any, c: str) -> IO[Unit]:  #283 (line in Coconut source)
    """
    hPutChar :: Handle -> Char -> IO ()
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(handle, c)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutChar)  #283 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def hPrint(handle: T.Any, x: T.Any) -> IO[Unit]:  #290 (line in Coconut source)
    """
    hPrint :: Show a => Handle -> a -> IO ()
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(hPutStrLn)(handle, show(x))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPrint)  #290 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def hFlush(handle: T.Any) -> IO[Unit]:  #297 (line in Coconut source)
    """
    hFlush :: Handle -> IO ()
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hFlush").flush() or ())  #301 (line in Coconut source)


# Buffering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hFlush)  #297 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def hSetBuffering(handle: T.Any, mode: BufferMode) -> IO[Unit]:  #307 (line in Coconut source)
    """
    hSetBuffering :: Handle -> BufferMode -> IO ()
    -- changes when what's written to a text handle reaches the file: at
    --  once, at the end of each line, or when the buffer fills up (Python
    --  chooses its size). Binary handles keep the buffering they have
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_buffering(_file(handle, "hSetBuffering"), mode))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetBuffering)  #307 (line in Coconut source)


def _set_buffering(file: T.Any, mode: BufferMode) -> Unit:  #317 (line in Coconut source)
    if (hasattr)(file, "reconfigure"):  #318 (line in Coconut source)
        file.reconfigure(line_buffering=(isinstance)(mode, LineBuffering), write_through=(isinstance)(mode, NoBuffering))  #319 (line in Coconut source)
    file.flush()  #320 (line in Coconut source)
    return ()  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_buffering)  #317 (line in Coconut source)


if TYPE_CHECKING:  #324 (line in Coconut source)
    def _get_buffering(file: T.Any) -> BufferMode:  #324 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #324 (line in Coconut source)
else:  #324 (line in Coconut source)
    @_coconut_match_params('0 file', {"file": 'T.Any', "return": 'BufferMode'})  #324 (line in Coconut source)
    def _get_buffering(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #324 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #324 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #324 (line in Coconut source)

        if TYPE_CHECKING:  #324 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #324 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #324 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #324 (line in Coconut source)
        if not _coconut_match_check_3:  #326 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #326 (line in Coconut source)
            if TYPE_CHECKING:  #326 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #326 (line in Coconut source)
                file = _coconut_sentinel  #326 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #326 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #326 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_15  #326 (line in Coconut source)
                if not _coconut_match_kwargs:  #326 (line in Coconut source)
                    _coconut_match_check_3 = True  #326 (line in Coconut source)
            if _coconut_match_check_3:  #326 (line in Coconut source)
                file = _coconut_match_set_name_file  #326 (line in Coconut source)
                if getattr(file, "write_through", False):  #326 (line in Coconut source)

                    return NoBuffering()  #326 (line in Coconut source)
                else:  #326 (line in Coconut source)
                    _coconut_match_check_3 = False  #326 (line in Coconut source)

        if not _coconut_match_check_3:  #327 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #327 (line in Coconut source)
            if TYPE_CHECKING:  #327 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #327 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #327 (line in Coconut source)
                file = _coconut_sentinel  #327 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #327 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #327 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_16  #327 (line in Coconut source)
                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                    _coconut_match_check_3 = True  #327 (line in Coconut source)
            if _coconut_match_check_3:  #327 (line in Coconut source)
                file = _coconut_match_set_name_file  #327 (line in Coconut source)
                if getattr(file, "line_buffering", False):  #327 (line in Coconut source)

                    return LineBuffering()  #327 (line in Coconut source)
                else:  #327 (line in Coconut source)
                    _coconut_match_check_3 = False  #327 (line in Coconut source)

        if not _coconut_match_check_3:  #328 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #328 (line in Coconut source)
            if TYPE_CHECKING:  #328 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #328 (line in Coconut source)
            if _coconut_match_args_len == 1:  #328 (line in Coconut source)
                if not _coconut_match_kwargs:  #328 (line in Coconut source)
                    _coconut_match_check_3 = True  #328 (line in Coconut source)
            if _coconut_match_check_3:  #328 (line in Coconut source)

                return BlockBuffering(nothing)  #328 (line in Coconut source)



        if _coconut_match_check_3 is False:  #324 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_buffering:', _coconut_match_args, _coconut_match_kwargs)  #324 (line in Coconut source)




@_coconut_tco  #331 (line in Coconut source)
def hGetBuffering(handle: T.Any) -> IO[BufferMode]:  #331 (line in Coconut source)
    """
    hGetBuffering :: Handle -> IO BufferMode
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_buffering(_file(handle, "hGetBuffering")))  #335 (line in Coconut source)


# Seeking and file sizes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetBuffering)  #331 (line in Coconut source)


class _coconut_union_SeekMode(_coconut.union_base):  #341 (line in Coconut source)
    """
    data SeekMode = AbsoluteSeek | RelativeSeek | SeekFromEnd
    """  #344 (line in Coconut source)
    __slots__ = ()  #341 (line in Coconut source)
    if TYPE_CHECKING:  #341 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AbsoluteSeek], _coconut.typing.Type[RelativeSeek], _coconut.typing.Type[SeekFromEnd]], ...]]'  #341 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SeekMode]]'  #341 (line in Coconut source)
    else:  #341 (line in Coconut source)
        _coconut_union_variants = ('AbsoluteSeek', 'RelativeSeek', 'SeekFromEnd')  #341 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SeekMode'))(_coconut_union_SeekMode)  #341 (line in Coconut source)
class AbsoluteSeek(_coconut_union_SeekMode, _coconut.collections.namedtuple("AbsoluteSeek", ()), _coconut.union_variant):  #345 (line in Coconut source)
    __slots__ = ()  #345 (line in Coconut source)
    _coconut_is_data = True  #345 (line in Coconut source)
    __match_args__ = ()  #345 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #345 (line in Coconut source)
    def __eq__(self, other):  #345 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #345 (line in Coconut source)
    def __hash__(self):  #345 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #345 (line in Coconut source)
    if not TYPE_CHECKING:  #345 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #345 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #345 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #345 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #345 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #345 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #345 (line in Coconut source)

class RelativeSeek(_coconut_union_SeekMode, _coconut.collections.namedtuple("RelativeSeek", ()), _coconut.union_variant):  #346 (line in Coconut source)
    __slots__ = ()  #346 (line in Coconut source)
    _coconut_is_data = True  #346 (line in Coconut source)
    __match_args__ = ()  #346 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #346 (line in Coconut source)
    def __eq__(self, other):  #346 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #346 (line in Coconut source)
    def __hash__(self):  #346 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #346 (line in Coconut source)
    if not TYPE_CHECKING:  #346 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #346 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #346 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #346 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #346 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #346 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #346 (line in Coconut source)

class SeekFromEnd(_coconut_union_SeekMode, _coconut.collections.namedtuple("SeekFromEnd", ()), _coconut.union_variant):  #347 (line in Coconut source)
    __slots__ = ()  #347 (line in Coconut source)
    _coconut_is_data = True  #347 (line in Coconut source)
    __match_args__ = ()  #347 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #347 (line in Coconut source)
    def __eq__(self, other):  #347 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #347 (line in Coconut source)
    def __hash__(self):  #347 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #347 (line in Coconut source)
    if not TYPE_CHECKING:  #347 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #347 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #347 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #347 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #347 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #347 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #347 (line in Coconut source)



if TYPE_CHECKING:  #341 (line in Coconut source)
    SeekMode = AbsoluteSeek | RelativeSeek | SeekFromEnd  #341 (line in Coconut source)
else:  #341 (line in Coconut source)
    _coconut_union_SeekMode.__union_variants__ = (AbsoluteSeek, RelativeSeek, SeekFromEnd)  #341 (line in Coconut source)
    _coconut_union_SeekMode.__union__ = _coconut_union_SeekMode  #341 (line in Coconut source)
    SeekMode = _coconut_union_SeekMode  #341 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def hTell(handle: T.Any) -> IO[int]:  #350 (line in Coconut source)
    """
    hTell :: Handle -> IO Integer
    -- the position in the file, in bytes for a binary handle; for a text
    --  handle, what it's for is to be given back to hSeek
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hTell").tell())  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hTell)  #350 (line in Coconut source)


def _end_of(file: T.Any) -> int:  #359 (line in Coconut source)
    """The position of the end of file, leaving file where it was."""  #360 (line in Coconut source)
    pos = file.tell()  #361 (line in Coconut source)
    end = file.seek(0, _os.SEEK_END)  #362 (line in Coconut source)
    file.seek(pos)  #363 (line in Coconut source)
    return end  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end_of)  #359 (line in Coconut source)


if TYPE_CHECKING:  #367 (line in Coconut source)
    def _seek_target(file: T.Any, mode: SeekMode, offset: int) -> int:  #367 (line in Coconut source)
        """The absolute position to seek to (Python only seeks relatively in binary files)."""  #367 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #367 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(file: T.Any, mode: SeekMode, offset: int) -> None:  #367 (line in Coconut source)
        if _coconut.isinstance(mode, AbsoluteSeek) or _coconut.isinstance(mode, RelativeSeek) or _coconut.isinstance(mode, SeekFromEnd):  #367 (line in Coconut source)
            pass  #367 (line in Coconut source)
        else:  #367 (line in Coconut source)
            _coconut.match_must_be_total(mode)  #367 (line in Coconut source)

else:  #367 (line in Coconut source)
    @_coconut_match_params('2 file, mode, offset', {"file": 'T.Any', "mode": 'SeekMode', "offset": 'int', "return": 'int'})  #367 (line in Coconut source)
    def _seek_target(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #367 (line in Coconut source)
        """The absolute position to seek to (Python only seeks relatively in binary files)."""  #367 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #367 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #367 (line in Coconut source)

        if TYPE_CHECKING:  #367 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #367 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #367 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #367 (line in Coconut source)
        if not _coconut_match_check_4:  #370 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #370 (line in Coconut source)
            if TYPE_CHECKING:  #370 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #370 (line in Coconut source)
                offset = _coconut_sentinel  #370 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("offset" in _coconut_match_kwargs)):  #370 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #370 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("offset")  #370 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, AbsoluteSeek):  #370 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is AbsoluteSeek and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, AbsoluteSeek, 'AbsoluteSeek', 0)  #370 (line in Coconut source)
                    _coconut_match_set_name_offset = _coconut_match_temp_18  #370 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_4 = True  #370 (line in Coconut source)
            if _coconut_match_check_4:  #370 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #370 (line in Coconut source)

                return offset  #370 (line in Coconut source)

        if not _coconut_match_check_4:  #371 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #371 (line in Coconut source)
            if TYPE_CHECKING:  #371 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #371 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #371 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #371 (line in Coconut source)
                file = _coconut_sentinel  #371 (line in Coconut source)
                offset = _coconut_sentinel  #371 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("file" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("offset" in _coconut_match_kwargs)):  #371 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_args[0]  #371 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #371 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("offset")  #371 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, RelativeSeek):  #371 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is RelativeSeek and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, RelativeSeek, 'RelativeSeek', 0)  #371 (line in Coconut source)
                    _coconut_match_set_name_offset = _coconut_match_temp_21  #371 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #371 (line in Coconut source)
                        if not _coconut_match_kwargs:  #371 (line in Coconut source)
                            _coconut_match_check_4 = True  #371 (line in Coconut source)
            if _coconut_match_check_4:  #371 (line in Coconut source)
                file = _coconut_match_set_name_file  #371 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #371 (line in Coconut source)

                return file.tell() + offset  #371 (line in Coconut source)

        if not _coconut_match_check_4:  #372 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #372 (line in Coconut source)
            if TYPE_CHECKING:  #372 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #372 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #372 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #372 (line in Coconut source)
                file = _coconut_sentinel  #372 (line in Coconut source)
                offset = _coconut_sentinel  #372 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("file" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("offset" in _coconut_match_kwargs)):  #372 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_args[0]  #372 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #372 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("offset")  #372 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, SeekFromEnd):  #372 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is SeekFromEnd and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, SeekFromEnd, 'SeekFromEnd', 0)  #372 (line in Coconut source)
                    _coconut_match_set_name_offset = _coconut_match_temp_24  #372 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #372 (line in Coconut source)
                        if not _coconut_match_kwargs:  #372 (line in Coconut source)
                            _coconut_match_check_4 = True  #372 (line in Coconut source)
            if _coconut_match_check_4:  #372 (line in Coconut source)
                file = _coconut_match_set_name_file  #372 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #372 (line in Coconut source)

                return _end_of(file) + offset  #372 (line in Coconut source)



        if _coconut_match_check_4 is False:  #367 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _seek_target:', _coconut_match_args, _coconut_match_kwargs)  #367 (line in Coconut source)




def _seek(handle: T.Any, mode: SeekMode, offset: int) -> Unit:  #375 (line in Coconut source)
    file = _file(handle, "hSeek")  #376 (line in Coconut source)
    target = _seek_target(file, mode, offset)  #377 (line in Coconut source)
    if target < 0:  #378 (line in Coconut source)
        raise _io_error(InvalidArgument(), "hSeek", "negative position", handle)  #379 (line in Coconut source)
    file.seek(target)  #380 (line in Coconut source)
    return ()  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seek)  #375 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def hSeek(handle: T.Any, mode: SeekMode, offset: int) -> IO[Unit]:  #384 (line in Coconut source)
    """
    hSeek :: Handle -> SeekMode -> Integer -> IO ()
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _seek(handle, mode, offset))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSeek)  #384 (line in Coconut source)


class HandlePosn(_coconut.typing.NamedTuple("HandlePosn", [("handle", 'T.Any'), ("position", 'int')])):  #391 (line in Coconut source)
    """
    data HandlePosn
    -- a position in a file, from hGetPosn, that hSetPosn returns to
    """  #395 (line in Coconut source)
    __slots__ = ()  #391 (line in Coconut source)
    _coconut_is_data = True  #391 (line in Coconut source)
    __match_args__ = ('handle', 'position')  #391 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #391 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #391 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #391 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #391 (line in Coconut source)
    def __eq__(self, other):  #391 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #391 (line in Coconut source)
    def __hash__(self):  #391 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #391 (line in Coconut source)
    if not TYPE_CHECKING:  #391 (line in Coconut source)
        handle: T.Any  #391 (line in Coconut source)
        position: int  #391 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #391 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #391 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #391 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #391 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #391 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handle, position,) = _coconut.data_field_getters(2)  #391 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #391 (line in Coconut source)

    def __show__(self) -> str:  #396 (line in Coconut source)
        return f"{self.handle!r} at position {self.position}"  #396 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handle', 'position'))  #396 (line in Coconut source)

@_coconut_tco  #399 (line in Coconut source)
def hGetPosn(handle: T.Any) -> IO[HandlePosn]:  #399 (line in Coconut source)
    """
    hGetPosn :: Handle -> IO HandlePosn
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: HandlePosn(handle, _file(handle, "hGetPosn").tell()))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetPosn)  #399 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def hSetPosn(posn: HandlePosn) -> IO[Unit]:  #406 (line in Coconut source)
    """
    hSetPosn :: HandlePosn -> IO ()
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of(hSeek)(posn.handle, AbsoluteSeek(), posn.position)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetPosn)  #406 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def _file_size(file: T.Any) -> int:  #413 (line in Coconut source)
    file.flush()  #414 (line in Coconut source)
    return _coconut_tail_call_of(_end_of)(file)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_size)  #413 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def hFileSize(handle: T.Any) -> IO[int]:  #418 (line in Coconut source)
    """
    hFileSize :: Handle -> IO Integer
    -- in bytes
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file_size(_file(handle, "hFileSize")))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hFileSize)  #418 (line in Coconut source)


def _set_file_size(file: T.Any, size: int) -> Unit:  #426 (line in Coconut source)
    file.flush()  #427 (line in Coconut source)
    file.truncate(size)  #428 (line in Coconut source)
    return ()  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_file_size)  #426 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def hSetFileSize(handle: T.Any, size: int) -> IO[Unit]:  #432 (line in Coconut source)
    """
    hSetFileSize :: Handle -> Integer -> IO ()
    -- truncates the file, or extends it with zero bytes
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_file_size(_file(handle, "hSetFileSize"), size))  #437 (line in Coconut source)


# Properties of handles:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetFileSize)  #432 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def _closed(handle: T.Any) -> bool:  #443 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(handle, "closed", False)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #443 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def hIsOpen(handle: T.Any) -> IO[bool]:  #446 (line in Coconut source)
    """
    hIsOpen :: Handle -> IO Bool
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: not _closed(handle))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsOpen)  #446 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def hIsClosed(handle: T.Any) -> IO[bool]:  #453 (line in Coconut source)
    """
    hIsClosed :: Handle -> IO Bool
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _closed(handle))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsClosed)  #453 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def hIsReadable(handle: T.Any) -> IO[bool]:  #460 (line in Coconut source)
    """
    hIsReadable :: Handle -> IO Bool
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsReadable").readable())  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsReadable)  #460 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def hIsWritable(handle: T.Any) -> IO[bool]:  #467 (line in Coconut source)
    """
    hIsWritable :: Handle -> IO Bool
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsWritable").writable())  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsWritable)  #467 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def hIsSeekable(handle: T.Any) -> IO[bool]:  #474 (line in Coconut source)
    """
    hIsSeekable :: Handle -> IO Bool
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsSeekable").seekable())  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsSeekable)  #474 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def hIsTerminalDevice(handle: T.Any) -> IO[bool]:  #481 (line in Coconut source)
    """
    hIsTerminalDevice :: Handle -> IO Bool
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsTerminalDevice").isatty())  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsTerminalDevice)  #481 (line in Coconut source)


if TYPE_CHECKING:  #488 (line in Coconut source)
    def _show_buffering(mode: BufferMode) -> str:  #488 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #488 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(mode: BufferMode) -> None:  #488 (line in Coconut source)
        if _coconut.isinstance(mode, NoBuffering) or _coconut.isinstance(mode, LineBuffering) or _coconut.isinstance(mode, BlockBuffering):  #488 (line in Coconut source)
            pass  #488 (line in Coconut source)
        else:  #488 (line in Coconut source)
            _coconut.match_must_be_total(mode)  #488 (line in Coconut source)

else:  #488 (line in Coconut source)
    @_coconut_match_params('1 mode', {"mode": 'BufferMode', "return": 'str'})  #488 (line in Coconut source)
    def _show_buffering(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #488 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #488 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #488 (line in Coconut source)

        if TYPE_CHECKING:  #488 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #488 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #488 (line in Coconut source)
        if not _coconut_match_check_5:  #490 (line in Coconut source)
            if _coconut_match_args_len == 1:  #490 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #490 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, NoBuffering):  #490 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is NoBuffering and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, NoBuffering, 'NoBuffering', 0)  #490 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #490 (line in Coconut source)
                        if not _coconut_match_kwargs:  #490 (line in Coconut source)
                            _coconut_match_check_5 = True  #490 (line in Coconut source)
            if _coconut_match_check_5:  #490 (line in Coconut source)

                return "none"  #490 (line in Coconut source)

        if not _coconut_match_check_5:  #491 (line in Coconut source)
            if TYPE_CHECKING:  #491 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #491 (line in Coconut source)
            if _coconut_match_args_len == 1:  #491 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #491 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, LineBuffering):  #491 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is LineBuffering and _coconut.len(_coconut_match_temp_28) == 0 else _coconut_match_data_fields(_coconut_match_temp_28, LineBuffering, 'LineBuffering', 0)  #491 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #491 (line in Coconut source)
                        if not _coconut_match_kwargs:  #491 (line in Coconut source)
                            _coconut_match_check_5 = True  #491 (line in Coconut source)
            if _coconut_match_check_5:  #491 (line in Coconut source)

                return "line"  #491 (line in Coconut source)

        if not _coconut_match_check_5:  #492 (line in Coconut source)
            if TYPE_CHECKING:  #492 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #492 (line in Coconut source)
            if _coconut_match_args_len == 1:  #492 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #492 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, BlockBuffering):  #492 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is BlockBuffering and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, BlockBuffering, 'BlockBuffering', 1)  #492 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #492 (line in Coconut source)
                        if not _coconut_match_kwargs:  #492 (line in Coconut source)
                            _coconut_match_check_5 = True  #492 (line in Coconut source)
            if _coconut_match_check_5:  #492 (line in Coconut source)

                return "block (default)"  #492 (line in Coconut source)



        if _coconut_match_check_5 is False:  #488 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_buffering:', _coconut_match_args, _coconut_match_kwargs)  #488 (line in Coconut source)




if TYPE_CHECKING:  #495 (line in Coconut source)
    def _show_handle(handle: T.Any) -> str:  #495 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #495 (line in Coconut source)
else:  #495 (line in Coconut source)
    @_coconut_match_params('0 handle', {"handle": 'T.Any', "return": 'str'})  #495 (line in Coconut source)
    def _show_handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #495 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #495 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #495 (line in Coconut source)

        if TYPE_CHECKING:  #495 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #495 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #495 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #495 (line in Coconut source)
        if not _coconut_match_check_6:  #497 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #497 (line in Coconut source)
            if TYPE_CHECKING:  #497 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_sentinel  #497 (line in Coconut source)
                handle = _coconut_sentinel  #497 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)):  #497 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #497 (line in Coconut source)
                if (_closed)(_coconut_match_temp_32):  #497 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_temp_32  #497 (line in Coconut source)
                    if not _coconut_match_kwargs:  #497 (line in Coconut source)
                        _coconut_match_check_6 = True  #497 (line in Coconut source)
            if _coconut_match_check_6:  #497 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #497 (line in Coconut source)

                return f"{{loc={_location(handle)},type=closed}}"  #497 (line in Coconut source)

        if not _coconut_match_check_6:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #498 (line in Coconut source)
            if TYPE_CHECKING:  #498 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #498 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_sentinel  #498 (line in Coconut source)
                handle = _coconut_sentinel  #498 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #498 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_temp_33  #498 (line in Coconut source)
                if not _coconut_match_kwargs:  #498 (line in Coconut source)
                    _coconut_match_check_6 = True  #498 (line in Coconut source)
            if _coconut_match_check_6:  #498 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #498 (line in Coconut source)

                _coconut_where_access_0 = " and ".join((kind for kind in ("readable", "writable") if getattr(handle, kind)()))  #500 (line in Coconut source)


                return f"{{loc={_location(handle)},type={_coconut_where_access_0},buffering={_show_buffering(_get_buffering(handle))}}}"  #499 (line in Coconut source)


        if _coconut_match_check_6 is False:  #495 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_handle:', _coconut_match_args, _coconut_match_kwargs)  #495 (line in Coconut source)




def _location(handle: T.Any) -> str:  #499 (line in Coconut source)
    return (repr(handle) if (isinstance)(handle, _StdHandle) else str(getattr(handle, "name", handle)))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_location)  #503 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def hShow(handle: T.Any) -> IO[str]:  #508 (line in Coconut source)
    """
    hShow :: Handle -> IO String
    -- describes the handle's current state, for debugging
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _show_handle(handle))  #513 (line in Coconut source)


# Text encodings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hShow)  #508 (line in Coconut source)


class TextEncoding(_coconut.typing.NamedTuple("TextEncoding", [("textEncodingName", 'str'), ("codec", 'str'), ("errors", 'str')])):  #519 (line in Coconut source)
    """
    data TextEncoding
    -- how a text handle's characters are stored as bytes: a name, the
    --  Python codec it stands for, and what to do with characters that it
    --  can't encode or decode
    """  #525 (line in Coconut source)
    __slots__ = ()  #519 (line in Coconut source)
    _coconut_is_data = True  #519 (line in Coconut source)
    __match_args__ = ('textEncodingName', 'codec', 'errors')  #519 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #519 (line in Coconut source)
    def __eq__(self, other):  #519 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #519 (line in Coconut source)
    def __hash__(self):  #519 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #519 (line in Coconut source)
    if not TYPE_CHECKING:  #519 (line in Coconut source)
        textEncodingName: str  #519 (line in Coconut source)
        codec: str  #519 (line in Coconut source)
        errors: str  #519 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #519 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #519 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #519 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #519 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #519 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (textEncodingName, codec, errors,) = _coconut.data_field_getters(3)  #519 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #519 (line in Coconut source)
    def __new__(cls, textEncodingName: str, codec: str, errors: str="strict"):  #519 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (textEncodingName, codec, errors))  #519 (line in Coconut source)
    if not TYPE_CHECKING:  #519 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #519 (line in Coconut source)
        _field_defaults = {"errors": __new__.__defaults__[0]}  #519 (line in Coconut source)

    def __show__(self) -> str:  #526 (line in Coconut source)
        return self.textEncodingName  #526 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('textEncodingName', 'codec', 'errors'))  #526 (line in Coconut source)

latin1 = TextEncoding("ISO-8859-1", "latin-1")  #529 (line in Coconut source)
utf8 = TextEncoding("UTF-8", "utf-8")  #530 (line in Coconut source)
utf8_bom = TextEncoding("UTF-8BOM", "utf-8-sig")  #531 (line in Coconut source)
utf16 = TextEncoding("UTF-16", "utf-16")  #532 (line in Coconut source)
utf16le = TextEncoding("UTF-16LE", "utf-16-le")  #533 (line in Coconut source)
utf16be = TextEncoding("UTF-16BE", "utf-16-be")  #534 (line in Coconut source)
utf32 = TextEncoding("UTF-32", "utf-32")  #535 (line in Coconut source)
utf32le = TextEncoding("UTF-32LE", "utf-32-le")  #536 (line in Coconut source)
utf32be = TextEncoding("UTF-32BE", "utf-32-be")  #537 (line in Coconut source)
#: -- each character is one byte
char8 = TextEncoding("binary", "latin-1")  #539 (line in Coconut source)
#: -- the encoding that openFile and readFile use
localeEncoding = (lambda codec: TextEncoding(codec, codec))(_locale.getpreferredencoding(False))  #541 (line in Coconut source)

#: GHC's suffixes for encoding names, as Python's error handlers
_error_suffixes: T.Dict[str, str] = {  #544 (line in Coconut source)
    "": "strict",  #545 (line in Coconut source)
    "IGNORE": "ignore",  #546 (line in Coconut source)
    "TRANSLIT": "replace",  #547 (line in Coconut source)
    "ROUNDTRIP": "surrogateescape"}  #548 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #544 (line in Coconut source)


def _make_encoding(name: str) -> TextEncoding:  #552 (line in Coconut source)
    codec, _, suffix = name.partition("//")  #553 (line in Coconut source)
    if suffix not in _error_suffixes or safe_call("".encode, codec).error is not None:  #554 (line in Coconut source)
        raise _io_error(InvalidArgument(), "mkTextEncoding", f"unknown encoding: {name}")  #555 (line in Coconut source)
    return TextEncoding(name, codec, _error_suffixes[suffix])  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_encoding)  #552 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def mkTextEncoding(name: str) -> IO[TextEncoding]:  #559 (line in Coconut source)
    """
    mkTextEncoding :: String -> IO TextEncoding
    -- the encoding called name, which can end in //IGNORE (to skip invalid
    --  characters), //TRANSLIT (to replace them), or //ROUNDTRIP
    """  #564 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _make_encoding(name))  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkTextEncoding)  #559 (line in Coconut source)


if TYPE_CHECKING:  #568 (line in Coconut source)
    def _reconfigure(handle: T.Any, location: str, **options: T.Any) -> Unit:  #568 (line in Coconut source)
        """Changes how a text handle translates text (which Python doesn't allow after reading from it)."""  #568 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #568 (line in Coconut source)
else:  #568 (line in Coconut source)
    @_coconut_match_params('0 handle, location, **options', {"handle": 'T.Any', "location": 'str', "options": 'T.Any', "return": 'Unit'})  #568 (line in Coconut source)
    def _reconfigure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #568 (line in Coconut source)
        """Changes how a text handle translates text (which Python doesn't allow after reading from it)."""  #568 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #568 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #568 (line in Coconut source)

        if TYPE_CHECKING:  #568 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #568 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #568 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #568 (line in Coconut source)
        if not _coconut_match_check_7:  #571 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #571 (line in Coconut source)
            if TYPE_CHECKING:  #571 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_sentinel  #571 (line in Coconut source)
                _coconut_match_set_name_location = _coconut_sentinel  #571 (line in Coconut source)
                handle = _coconut_sentinel  #571 (line in Coconut source)
                location = _coconut_sentinel  #571 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("location" in _coconut_match_kwargs)):  #571 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #571 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("location")  #571 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_temp_34  #571 (line in Coconut source)
                _coconut_match_set_name_location = _coconut_match_temp_35  #571 (line in Coconut source)
                _coconut_match_check_7 = True  #571 (line in Coconut source)
            if _coconut_match_check_7:  #571 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #571 (line in Coconut source)
                location = _coconut_match_set_name_location  #571 (line in Coconut source)
                if not (hasattr)(_file(handle, location), "reconfigure"):  #571 (line in Coconut source)

                    raise _io_error(UnsupportedOperation(), location, "not a text file handle", handle)  #572 (line in Coconut source)
                else:  #571 (line in Coconut source)
                    _coconut_match_check_7 = False  #571 (line in Coconut source)

        if not _coconut_match_check_7:  #573 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #573 (line in Coconut source)
            if TYPE_CHECKING:  #573 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #573 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_sentinel  #573 (line in Coconut source)
                _coconut_match_set_name_location = _coconut_sentinel  #573 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_sentinel  #573 (line in Coconut source)
                handle = _coconut_sentinel  #573 (line in Coconut source)
                location = _coconut_sentinel  #573 (line in Coconut source)
                options = _coconut_sentinel  #573 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("location" in _coconut_match_kwargs)):  #573 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #573 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("location")  #573 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_temp_36  #573 (line in Coconut source)
                _coconut_match_set_name_location = _coconut_match_temp_37  #573 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_kwargs  #573 (line in Coconut source)
                _coconut_match_check_7 = True  #573 (line in Coconut source)
            if _coconut_match_check_7:  #573 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #573 (line in Coconut source)
                location = _coconut_match_set_name_location  #573 (line in Coconut source)
                options = _coconut_match_set_name_options  #573 (line in Coconut source)

                return (() if (__coconut_none_coalesce_0__ := _file(handle, location).reconfigure(**options)) is None else __coconut_none_coalesce_0__)  #573 (line in Coconut source)



        if _coconut_match_check_7 is False:  #568 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reconfigure:', _coconut_match_args)  #568 (line in Coconut source)




@_coconut_tco  #576 (line in Coconut source)
def hSetEncoding(handle: T.Any, encoding: TextEncoding) -> IO[Unit]:  #576 (line in Coconut source)
    """
    hSetEncoding :: Handle -> TextEncoding -> IO ()
    -- (Python only allows this before anything is read from the handle)
    """  #580 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _reconfigure(handle, "hSetEncoding", encoding=encoding.codec, errors=encoding.errors))  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetEncoding)  #576 (line in Coconut source)


@_coconut_tco  #584 (line in Coconut source)
def _get_encoding(file: T.Any) -> Maybe[TextEncoding]:  #584 (line in Coconut source)
    codec = getattr(file, "encoding", None)  #585 (line in Coconut source)
    if codec is None:  #586 (line in Coconut source)
        return nothing  #586 (line in Coconut source)
    return _coconut_tail_call_of(Just)(TextEncoding(codec, codec, file.errors or "strict"))  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_encoding)  #584 (line in Coconut source)


@_coconut_tco  #589 (line in Coconut source)
def hGetEncoding(handle: T.Any) -> IO[Maybe[TextEncoding]]:  #589 (line in Coconut source)
    """
    hGetEncoding :: Handle -> IO (Maybe TextEncoding)
    -- Nothing for a binary handle
    """  #593 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_encoding(_file(handle, "hGetEncoding")))  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetEncoding)  #589 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def hSetBinaryMode(handle: T.Any, binary: bool) -> IO[Unit]:  #597 (line in Coconut source)
    """
    hSetBinaryMode :: Handle -> Bool -> IO ()
    -- in binary mode, a text handle's characters are its bytes, and
    --  newlines aren't translated
    """  #602 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (  #603 (line in Coconut source)
        _reconfigure(handle, "hSetBinaryMode", encoding=char8.codec, errors="strict", newline="") if binary  #604 (line in Coconut source)
        else _reconfigure(handle, "hSetBinaryMode", encoding=localeEncoding.codec, errors="strict", newline=None)))  #605 (line in Coconut source)


# Newlines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetBinaryMode)  #597 (line in Coconut source)


class _coconut_union_Newline(_coconut.union_base):  #612 (line in Coconut source)
    """
    data Newline = LF | CRLF
    """  #615 (line in Coconut source)
    __slots__ = ()  #612 (line in Coconut source)
    if TYPE_CHECKING:  #612 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LF], _coconut.typing.Type[CRLF]], ...]]'  #612 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Newline]]'  #612 (line in Coconut source)
    else:  #612 (line in Coconut source)
        _coconut_union_variants = ('LF', 'CRLF')  #612 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Newline'))(_coconut_union_Newline)  #612 (line in Coconut source)
class LF(_coconut_union_Newline, _coconut.collections.namedtuple("LF", ()), _coconut.union_variant):  #616 (line in Coconut source)
    __slots__ = ()  #616 (line in Coconut source)
    _coconut_is_data = True  #616 (line in Coconut source)
    __match_args__ = ()  #616 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #616 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #616 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #616 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #616 (line in Coconut source)
    def __eq__(self, other):  #616 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #616 (line in Coconut source)
    def __hash__(self):  #616 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #616 (line in Coconut source)
    if not TYPE_CHECKING:  #616 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #616 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #616 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #616 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #616 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #616 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #616 (line in Coconut source)

class CRLF(_coconut_union_Newline, _coconut.collections.namedtuple("CRLF", ()), _coconut.union_variant):  #617 (line in Coconut source)
    __slots__ = ()  #617 (line in Coconut source)
    _coconut_is_data = True  #617 (line in Coconut source)
    __match_args__ = ()  #617 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #617 (line in Coconut source)
    def __eq__(self, other):  #617 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #617 (line in Coconut source)
    def __hash__(self):  #617 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #617 (line in Coconut source)
    if not TYPE_CHECKING:  #617 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #617 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #617 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #617 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #617 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #617 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #617 (line in Coconut source)



if TYPE_CHECKING:  #612 (line in Coconut source)
    Newline = LF | CRLF  #612 (line in Coconut source)
else:  #612 (line in Coconut source)
    _coconut_union_Newline.__union_variants__ = (LF, CRLF)  #612 (line in Coconut source)
    _coconut_union_Newline.__union__ = _coconut_union_Newline  #612 (line in Coconut source)
    Newline = _coconut_union_Newline  #612 (line in Coconut source)

class NewlineMode(_coconut.typing.NamedTuple("NewlineMode", [("inputNL", 'Newline'), ("outputNL", 'Newline')])):  #620 (line in Coconut source)
    """
    data NewlineMode = NewlineMode {inputNL :: Newline, outputNL :: Newline}
    -- which newlines in a file "\n" stands for, when reading and writing
    """  #624 (line in Coconut source)


    __slots__ = ()  #620 (line in Coconut source)
    _coconut_is_data = True  #620 (line in Coconut source)
    __match_args__ = ('inputNL', 'outputNL')  #620 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #620 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #620 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #620 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #620 (line in Coconut source)
    def __eq__(self, other):  #620 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #620 (line in Coconut source)
    def __hash__(self):  #620 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #620 (line in Coconut source)
    if not TYPE_CHECKING:  #620 (line in Coconut source)
        inputNL: Newline  #620 (line in Coconut source)
        outputNL: Newline  #620 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #620 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #620 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #620 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #620 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #620 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inputNL, outputNL,) = _coconut.data_field_getters(2)  #620 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #620 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inputNL', 'outputNL'))  #620 (line in Coconut source)

nativeNewline: Newline = CRLF() if _os.linesep == "\r\n" else LF()  #627 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #627 (line in Coconut source)
universalNewlineMode = NewlineMode(CRLF(), nativeNewline)  #628 (line in Coconut source)
nativeNewlineMode = NewlineMode(nativeNewline, nativeNewline)  #629 (line in Coconut source)
noNewlineTranslation = NewlineMode(LF(), LF())  #630 (line in Coconut source)


if TYPE_CHECKING:  #633 (line in Coconut source)
    def _python_newline(mode: NewlineMode, readable: bool, writable: bool) -> _coconut.typing.Optional[str]:  #633 (line in Coconut source)
        """Python's newline argument for a mode, for reading (if readable) and writing (if writable)."""  #633 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #633 (line in Coconut source)
else:  #633 (line in Coconut source)
    @_coconut_match_params('3 mode, readable, writable', {"mode": 'NewlineMode', "readable": 'bool', "writable": 'bool', "return": '_coconut.typing.Optional[str]'})  #633 (line in Coconut source)
    def _python_newline(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #633 (line in Coconut source)
        """Python's newline argument for a mode, for reading (if readable) and writing (if writable)."""  #633 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #633 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #633 (line in Coconut source)

        if TYPE_CHECKING:  #633 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #633 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #633 (line in Coconut source)
        if not _coconut_match_check_8:  #636 (line in Coconut source)
            if _coconut_match_args_len == 3:  #636 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #636 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, NewlineMode):  #636 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is NewlineMode and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, NewlineMode, 'NewlineMode', 2)  #636 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #636 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39[0]  #636 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_39[1]  #636 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_40, LF)) and (_coconut.isinstance(_coconut_match_temp_41, LF)):  #636 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is LF and _coconut.len(_coconut_match_temp_40) == 0 else _coconut_match_data_fields(_coconut_match_temp_40, LF, 'LF', 0)  #636 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is LF and _coconut.len(_coconut_match_temp_41) == 0 else _coconut_match_data_fields(_coconut_match_temp_41, LF, 'LF', 0)  #636 (line in Coconut source)
                            if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_43 is not None):  #636 (line in Coconut source)
                                if not _coconut_match_kwargs:  #636 (line in Coconut source)
                                    _coconut_match_check_8 = True  #636 (line in Coconut source)
            if _coconut_match_check_8:  #636 (line in Coconut source)

                return "\n"  #636 (line in Coconut source)

        if not _coconut_match_check_8:  #637 (line in Coconut source)
            if TYPE_CHECKING:  #637 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #637 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_sentinel  #637 (line in Coconut source)
                out = _coconut_sentinel  #637 (line in Coconut source)
            if _coconut_match_args_len == 3:  #637 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #637 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, NewlineMode):  #637 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is NewlineMode and _coconut.len(_coconut_match_temp_44) == 2 else _coconut_match_data_fields(_coconut_match_temp_44, NewlineMode, 'NewlineMode', 2)  #637 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #637 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_temp_45[0]  #637 (line in Coconut source)
                        _coconut_match_set_name_out = _coconut_match_temp_45[1]  #637 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_46, CRLF):  #637 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is CRLF and _coconut.len(_coconut_match_temp_46) == 0 else _coconut_match_data_fields(_coconut_match_temp_46, CRLF, 'CRLF', 0)  #637 (line in Coconut source)
                            if _coconut_match_temp_47 is not None:  #637 (line in Coconut source)
                                if not _coconut_match_kwargs:  #637 (line in Coconut source)
                                    _coconut_match_check_8 = True  #637 (line in Coconut source)
            if _coconut_match_check_8:  #637 (line in Coconut source)
                out = _coconut_match_set_name_out  #637 (line in Coconut source)
                if out == nativeNewline:  #637 (line in Coconut source)

                    return None  #637 (line in Coconut source)
                else:  #637 (line in Coconut source)
                    _coconut_match_check_8 = False  #637 (line in Coconut source)

        if not _coconut_match_check_8:  #638 (line in Coconut source)
            if TYPE_CHECKING:  #638 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #638 (line in Coconut source)
            if _coconut_match_args_len == 3:  #638 (line in Coconut source)
                if _coconut_match_args[2] is False:  #638 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0]  #638 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_48, NewlineMode):  #638 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is NewlineMode and _coconut.len(_coconut_match_temp_48) == 2 else _coconut_match_data_fields(_coconut_match_temp_48, NewlineMode, 'NewlineMode', 2)  #638 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #638 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_temp_49[0]  #638 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_50, LF):  #638 (line in Coconut source)
                                _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is LF and _coconut.len(_coconut_match_temp_50) == 0 else _coconut_match_data_fields(_coconut_match_temp_50, LF, 'LF', 0)  #638 (line in Coconut source)
                                if _coconut_match_temp_51 is not None:  #638 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #638 (line in Coconut source)
                                        _coconut_match_check_8 = True  #638 (line in Coconut source)
            if _coconut_match_check_8:  #638 (line in Coconut source)

                return "\n"  #638 (line in Coconut source)

        if not _coconut_match_check_8:  #639 (line in Coconut source)
            if TYPE_CHECKING:  #639 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #639 (line in Coconut source)
            if _coconut_match_args_len == 3:  #639 (line in Coconut source)
                if _coconut_match_args[2] is False:  #639 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #639 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, NewlineMode):  #639 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is NewlineMode and _coconut.len(_coconut_match_temp_52) == 2 else _coconut_match_data_fields(_coconut_match_temp_52, NewlineMode, 'NewlineMode', 2)  #639 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #639 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_match_temp_53[0]  #639 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_54, CRLF):  #639 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is CRLF and _coconut.len(_coconut_match_temp_54) == 0 else _coconut_match_data_fields(_coconut_match_temp_54, CRLF, 'CRLF', 0)  #639 (line in Coconut source)
                                if _coconut_match_temp_55 is not None:  #639 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #639 (line in Coconut source)
                                        _coconut_match_check_8 = True  #639 (line in Coconut source)
            if _coconut_match_check_8:  #639 (line in Coconut source)

                return None  #639 (line in Coconut source)

        if not _coconut_match_check_8:  #640 (line in Coconut source)
            if TYPE_CHECKING:  #640 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #640 (line in Coconut source)
            if _coconut_match_args_len == 3:  #640 (line in Coconut source)
                if _coconut_match_args[1] is False:  #640 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #640 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, NewlineMode):  #640 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is NewlineMode and _coconut.len(_coconut_match_temp_56) == 2 else _coconut_match_data_fields(_coconut_match_temp_56, NewlineMode, 'NewlineMode', 2)  #640 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #640 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_match_temp_57[1]  #640 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_58, LF):  #640 (line in Coconut source)
                                _coconut_match_temp_59 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is LF and _coconut.len(_coconut_match_temp_58) == 0 else _coconut_match_data_fields(_coconut_match_temp_58, LF, 'LF', 0)  #640 (line in Coconut source)
                                if _coconut_match_temp_59 is not None:  #640 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #640 (line in Coconut source)
                                        _coconut_match_check_8 = True  #640 (line in Coconut source)
            if _coconut_match_check_8:  #640 (line in Coconut source)

                return "\n"  #640 (line in Coconut source)

        if not _coconut_match_check_8:  #641 (line in Coconut source)
            if TYPE_CHECKING:  #641 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #641 (line in Coconut source)
            if _coconut_match_args_len == 3:  #641 (line in Coconut source)
                if _coconut_match_args[1] is False:  #641 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0]  #641 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, NewlineMode):  #641 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is NewlineMode and _coconut.len(_coconut_match_temp_60) == 2 else _coconut_match_data_fields(_coconut_match_temp_60, NewlineMode, 'NewlineMode', 2)  #641 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #641 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_61[1]  #641 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_62, CRLF):  #641 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is CRLF and _coconut.len(_coconut_match_temp_62) == 0 else _coconut_match_data_fields(_coconut_match_temp_62, CRLF, 'CRLF', 0)  #641 (line in Coconut source)
                                if _coconut_match_temp_63 is not None:  #641 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #641 (line in Coconut source)
                                        _coconut_match_check_8 = True  #641 (line in Coconut source)
            if _coconut_match_check_8:  #641 (line in Coconut source)

                return "\r\n"  #641 (line in Coconut source)

        if not _coconut_match_check_8:  #642 (line in Coconut source)
            if TYPE_CHECKING:  #642 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #642 (line in Coconut source)
            if _coconut_match_args_len == 3:  #642 (line in Coconut source)
                if not _coconut_match_kwargs:  #642 (line in Coconut source)
                    _coconut_match_check_8 = True  #642 (line in Coconut source)
            if _coconut_match_check_8:  #642 (line in Coconut source)

                raise _io_error(  #643 (line in Coconut source)
                    UnsupportedOperation(), "hSetNewlineMode", "a handle for both reading and writing has to translate both")  #644 (line in Coconut source)



        if _coconut_match_check_8 is False:  #633 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _python_newline:', _coconut_match_args, _coconut_match_kwargs)  #633 (line in Coconut source)




@_coconut_tco  #648 (line in Coconut source)
def _set_newline_mode(handle: T.Any, mode: NewlineMode) -> Unit:  #648 (line in Coconut source)
    file = _file(handle, "hSetNewlineMode")  #649 (line in Coconut source)
    return _coconut_tail_call_of(_reconfigure)(handle, "hSetNewlineMode", newline=_python_newline(mode, file.readable(), file.writable()))  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_newline_mode)  #648 (line in Coconut source)


@_coconut_tco  #653 (line in Coconut source)
def hSetNewlineMode(handle: T.Any, mode: NewlineMode) -> IO[Unit]:  #653 (line in Coconut source)
    """
    hSetNewlineMode :: Handle -> NewlineMode -> IO ()
    -- (reading CRLF newlines also accepts "\n" and "\r", as Python does)
    """  #657 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_newline_mode(handle, mode))  #658 (line in Coconut source)


# Temporary files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetNewlineMode)  #653 (line in Coconut source)


def _open_temp(directory: str, template: str, binary: bool, private: bool) -> (_coconut.typing.Tuple[str, T.Any]):  #664 (line in Coconut source)
    stem, ext = _os.path.splitext(template)  #665 (line in Coconut source)
    fd, path = _tempfile.mkstemp(ext, stem, directory)  #666 (line in Coconut source)
    if not private:  #667 (line in Coconut source)
        umask = _os.umask(0)  #668 (line in Coconut source)
        _os.umask(umask)  #669 (line in Coconut source)
        _os.chmod(path, 0o666 & ~umask)  #670 (line in Coconut source)
    return (path, _os.fdopen(fd, "w+b" if binary else "w+"))  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_temp)  #664 (line in Coconut source)


@_coconut_tco  #674 (line in Coconut source)
def openTempFile(directory: str, template: str) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #674 (line in Coconut source)
    """
    openTempFile :: FilePath -> String -> IO (FilePath, Handle)
    -- creates a file in dir with a new name like template's, readable only
    --  by its owner, and opens it for reading and writing; e.g.
    --  openTempFile("/tmp", "foo.ext") makes something like /tmp/fooXYZ.ext.
    --  Deleting it is up to you
    """  #681 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, False, True))  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openTempFile)  #674 (line in Coconut source)


@_coconut_tco  #685 (line in Coconut source)
def openBinaryTempFile(directory: str, template: str) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #685 (line in Coconut source)
    """
    openBinaryTempFile :: FilePath -> String -> IO (FilePath, Handle)
    """  #688 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, True, True))  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryTempFile)  #685 (line in Coconut source)


@_coconut_tco  #692 (line in Coconut source)
def openTempFileWithDefaultPermissions(directory: str, template: str) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #692 (line in Coconut source)
    """
    openTempFileWithDefaultPermissions :: FilePath -> String -> IO (FilePath, Handle)
    """  #695 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, False, False))  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openTempFileWithDefaultPermissions)  #692 (line in Coconut source)


@_coconut_tco  #699 (line in Coconut source)
def openBinaryTempFileWithDefaultPermissions(directory: str, template: str) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #699 (line in Coconut source)
    """
    openBinaryTempFileWithDefaultPermissions :: FilePath -> String -> IO (FilePath, Handle)
    """  #702 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, True, False))  #703 (line in Coconut source)


# Terminals:


#: the termios module, where there is one (not on Windows)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryTempFileWithDefaultPermissions)  #699 (line in Coconut source)


_termios: T.Any = safe_call(_importlib.import_module, "termios").result_or(None)  #710 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #710 (line in Coconut source)


@_coconut_tco  #713 (line in Coconut source)
def _termios_attrs(handle: T.Any) -> T.Any:  #713 (line in Coconut source)
    """The handle's terminal attributes, or None if it isn't a terminal (or termios is missing)."""  #714 (line in Coconut source)
    if _termios is not None and (hasattr)(handle, "isatty") and handle.isatty():  #717 (line in Coconut source)
        return _coconut_tail_call_of(_termios.tcgetattr)(  #715 (line in Coconut source)
            handle.fileno())  #716 (line in Coconut source)
    return None  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_termios_attrs)  #713 (line in Coconut source)


def _get_echo(handle: T.Any) -> bool:  #720 (line in Coconut source)
    _coconut_where_attrs_0 = _termios_attrs(handle)  #722 (line in Coconut source)


    return _coconut_where_attrs_0 is None or bool(_coconut_where_attrs_0[3] & _termios.ECHO)  #721 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_echo)  #720 (line in Coconut source)


@_coconut_tco  #725 (line in Coconut source)
def hGetEcho(handle: T.Any) -> IO[bool]:  #725 (line in Coconut source)
    """
    hGetEcho :: Handle -> IO Bool
    -- whether the terminal echoes input (True for handles that aren't terminals)
    """  #729 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_echo(handle))  #730 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetEcho)  #725 (line in Coconut source)


def _set_echo(handle: T.Any, echo: bool) -> (_coconut.typing.Tuple[()]):  #733 (line in Coconut source)
    attrs = _termios_attrs(handle)  #734 (line in Coconut source)
    if attrs is not None:  #735 (line in Coconut source)
        lflag = attrs[3] | _termios.ECHO if echo else attrs[3] & ~_termios.ECHO  #736 (line in Coconut source)
        _termios.tcsetattr(handle.fileno(), _termios.TCSANOW, attrs[:3] + [lflag,] + attrs[4:])  #737 (line in Coconut source)
    return ()  #738 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_echo)  #733 (line in Coconut source)


@_coconut_tco  #741 (line in Coconut source)
def hSetEcho(handle: T.Any, echo: bool) -> IO[Unit]:  #741 (line in Coconut source)
    """
    hSetEcho :: Handle -> Bool -> IO ()
    -- turns terminal echo on or off (does nothing for handles that aren't
    --  terminals), as for reading a password
    """  #746 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_echo(handle, echo))  #747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetEcho)  #741 (line in Coconut source)


__all__ = [  #750 (line in Coconut source)
    "IO",  #751 (line in Coconut source)
    "asIO",  #752 (line in Coconut source)
    "unIO",  #753 (line in Coconut source)
    "runIO",  #754 (line in Coconut source)
    "fixIO",  #755 (line in Coconut source)
    "putStr",  #756 (line in Coconut source)
    "putChar",  #757 (line in Coconut source)
    "putStrLn",  #758 (line in Coconut source)
    "print",  #759 (line in Coconut source)
    "getChar",  #760 (line in Coconut source)
    "getLine",  #761 (line in Coconut source)
    "getContents",  #762 (line in Coconut source)
    "interact",  #763 (line in Coconut source)
    "readIO",  #764 (line in Coconut source)
    "readLn",  #765 (line in Coconut source)
    "FilePath",  #766 (line in Coconut source)
    "readFile",  #767 (line in Coconut source)
    "readFile_",  #768 (line in Coconut source)
    "writeFile",  #769 (line in Coconut source)
    "appendFile",  #770 (line in Coconut source)
    "IOError",  #771 (line in Coconut source)
    "ioError",  #772 (line in Coconut source)
    "userError",  #773 (line in Coconut source)
    "Handle",  #774 (line in Coconut source)
    "stdin",  #775 (line in Coconut source)
    "stdout",  #776 (line in Coconut source)
    "stderr",  #777 (line in Coconut source)
    "IOMode",  #778 (line in Coconut source)
    "ReadMode",  #779 (line in Coconut source)
    "WriteMode",  #780 (line in Coconut source)
    "AppendMode",  #781 (line in Coconut source)
    "ReadWriteMode",  #782 (line in Coconut source)
    "BufferMode",  #783 (line in Coconut source)
    "NoBuffering",  #784 (line in Coconut source)
    "LineBuffering",  #785 (line in Coconut source)
    "BlockBuffering",  #786 (line in Coconut source)
    "openFile",  #787 (line in Coconut source)
    "openBinaryFile",  #788 (line in Coconut source)
    "hClose",  #789 (line in Coconut source)
    "withFile",  #790 (line in Coconut source)
    "hGetLine",  #791 (line in Coconut source)
    "hGetContents",  #792 (line in Coconut source)
    "hGetContents_",  #793 (line in Coconut source)
    "hGetChar",  #794 (line in Coconut source)
    "hIsEOF",  #795 (line in Coconut source)
    "isEOF",  #796 (line in Coconut source)
    "hPutStr",  #797 (line in Coconut source)
    "hPutStrLn",  #798 (line in Coconut source)
    "hPutChar",  #799 (line in Coconut source)
    "hPrint",  #800 (line in Coconut source)
    "hFlush",  #801 (line in Coconut source)
    "hSetBuffering",  #802 (line in Coconut source)
    "hGetEcho",  #803 (line in Coconut source)
    "hSetEcho",  #804 (line in Coconut source)
    "getContents_",  #805 (line in Coconut source)
    "withBinaryFile",  #806 (line in Coconut source)
    "hLookAhead",  #807 (line in Coconut source)
    "hWaitForInput",  #808 (line in Coconut source)
    "hReady",  #809 (line in Coconut source)
    "hGetBuffering",  #810 (line in Coconut source)
    "SeekMode",  #811 (line in Coconut source)
    "AbsoluteSeek",  #812 (line in Coconut source)
    "RelativeSeek",  #813 (line in Coconut source)
    "SeekFromEnd",  #814 (line in Coconut source)
    "hTell",  #815 (line in Coconut source)
    "hSeek",  #816 (line in Coconut source)
    "HandlePosn",  #817 (line in Coconut source)
    "hGetPosn",  #818 (line in Coconut source)
    "hSetPosn",  #819 (line in Coconut source)
    "hFileSize",  #820 (line in Coconut source)
    "hSetFileSize",  #821 (line in Coconut source)
    "hIsOpen",  #822 (line in Coconut source)
    "hIsClosed",  #823 (line in Coconut source)
    "hIsReadable",  #824 (line in Coconut source)
    "hIsWritable",  #825 (line in Coconut source)
    "hIsSeekable",  #826 (line in Coconut source)
    "hIsTerminalDevice",  #827 (line in Coconut source)
    "hShow",  #828 (line in Coconut source)
    "TextEncoding",  #829 (line in Coconut source)
    "latin1",  #830 (line in Coconut source)
    "utf8",  #831 (line in Coconut source)
    "utf8_bom",  #832 (line in Coconut source)
    "utf16",  #833 (line in Coconut source)
    "utf16le",  #834 (line in Coconut source)
    "utf16be",  #835 (line in Coconut source)
    "utf32",  #836 (line in Coconut source)
    "utf32le",  #837 (line in Coconut source)
    "utf32be",  #838 (line in Coconut source)
    "char8",  #839 (line in Coconut source)
    "localeEncoding",  #840 (line in Coconut source)
    "mkTextEncoding",  #841 (line in Coconut source)
    "hSetEncoding",  #842 (line in Coconut source)
    "hGetEncoding",  #843 (line in Coconut source)
    "hSetBinaryMode",  #844 (line in Coconut source)
    "Newline",  #845 (line in Coconut source)
    "LF",  #846 (line in Coconut source)
    "CRLF",  #847 (line in Coconut source)
    "NewlineMode",  #848 (line in Coconut source)
    "nativeNewline",  #849 (line in Coconut source)
    "universalNewlineMode",  #850 (line in Coconut source)
    "nativeNewlineMode",  #851 (line in Coconut source)
    "noNewlineTranslation",  #852 (line in Coconut source)
    "hSetNewlineMode",  #853 (line in Coconut source)
    "openTempFile",  #854 (line in Coconut source)
    "openBinaryTempFile",  #855 (line in Coconut source)
    "openTempFileWithDefaultPermissions",  #856 (line in Coconut source)
    "openBinaryTempFileWithDefaultPermissions"]  #857 (line in Coconut source)
