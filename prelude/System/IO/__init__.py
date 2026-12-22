#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaa77c648

# Compiled with Coconut version 3.4.0-post_dev11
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
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
    def _python_mode(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #83 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #83 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #83 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #83 (line in Coconut source)
        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if not TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 1)  #85 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], ReadMode)):  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
                if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #85 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ReadMode):  #85 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, ReadMode, 'ReadMode', 0)  #85 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #85 (line in Coconut source)
                            if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                _coconut_match_check_0 = True  #85 (line in Coconut source)

            if _coconut_match_check_0:  #85 (line in Coconut source)

                    return "r"  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], WriteMode)):  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
                if TYPE_CHECKING:  #86 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #86 (line in Coconut source)
                if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #86 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, WriteMode):  #86 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, WriteMode, 'WriteMode', 0)  #86 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #86 (line in Coconut source)
                            if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                _coconut_match_check_0 = True  #86 (line in Coconut source)

            if _coconut_match_check_0:  #86 (line in Coconut source)

                    return "w"  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], AppendMode)):  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
                if TYPE_CHECKING:  #87 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #87 (line in Coconut source)
                if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #87 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, AppendMode):  #87 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, AppendMode, 'AppendMode', 0)  #87 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #87 (line in Coconut source)
                            if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                _coconut_match_check_0 = True  #87 (line in Coconut source)

            if _coconut_match_check_0:  #87 (line in Coconut source)

                    return "a"  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], ReadWriteMode)):  #88 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
                if TYPE_CHECKING:  #88 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #88 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, ReadWriteMode):  #88 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, ReadWriteMode, 'ReadWriteMode', 0)  #88 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #88 (line in Coconut source)
                            if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)

            if _coconut_match_check_0:  #88 (line in Coconut source)

                    return "r+"  #88 (line in Coconut source)


# Opening and closing files:



        if _coconut_match_check_0 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _python_mode:', _coconut_match_args)  #83 (line in Coconut source)




@_coconut_tco  #94 (line in Coconut source)
def openFile(path: str, mode: IOMode) -> IO[T.Any]:  #94 (line in Coconut source)
    """
    openFile :: FilePath -> IOMode -> IO Handle
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: open(path, _python_mode(mode)))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openFile)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def openBinaryFile(path: str, mode: IOMode) -> IO[T.Any]:  #101 (line in Coconut source)
    """
    openBinaryFile :: FilePath -> IOMode -> IO Handle
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: open(path, _python_mode(mode) + "b"))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryFile)  #101 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def withBinaryFile(path: str, mode: IOMode, func: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_R_0]]) -> IO[_coconut_typevar_R_0]:  #108 (line in Coconut source)
    """
    withBinaryFile :: FilePath -> IOMode -> (Handle -> IO r) -> IO r
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(openBinaryFile(path, mode), hClose, func)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBinaryFile)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def hClose(handle: T.Any) -> IO[Unit]:  #115 (line in Coconut source)
    """
    hClose :: Handle -> IO ()
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: handle.close() or ())  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClose)  #115 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def withFile(path: str, mode: IOMode, func: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_R_1]]) -> IO[_coconut_typevar_R_1]:  #122 (line in Coconut source)
    """
    withFile :: FilePath -> IOMode -> (Handle -> IO r) -> IO r
    -- the handle is closed when func's action finishes (or raises)
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(openFile(path, mode), hClose, func)  #127 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFile)  #122 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _io_error(t: IOErrorType, location: str, description: str, handle: T.Any=None) -> OSError:  #133 (line in Coconut source)
    return _coconut_tail_call_of(_make)(t, location, description, handle, None)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_io_error)  #133 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def hGetLine(handle: T.Any) -> IO[str]:  #137 (line in Coconut source)
    """
    hGetLine :: Handle -> IO String
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_line(handle, "hGetLine"))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetLine)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def hGetContents(handle: T.Any) -> IO[str]:  #144 (line in Coconut source)
    """
    hGetContents :: Handle -> IO String
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_all(handle, "hGetContents"))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetContents)  #144 (line in Coconut source)


hGetContents_ = hGetContents  #151 (line in Coconut source)
getContents_ = getContents  #152 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def hGetChar(handle: T.Any) -> IO[str]:  #155 (line in Coconut source)
    """
    hGetChar :: Handle -> IO Char
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_char(handle, "hGetChar"))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetChar)  #155 (line in Coconut source)


if TYPE_CHECKING:  #162 (line in Coconut source)
    def _peek_char(file: T.Any) -> T.Any:  #162 (line in Coconut source)
        """The next character (or byte) of file, or "" at its end, leaving it to be read."""  #162 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    @_coconut_match_params('0 file', {"file": 'T.Any', "return": 'T.Any'})  #162 (line in Coconut source)
    def _peek_char(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)
        """The next character (or byte) of file, or "" at its end, leaving it to be read."""  #162 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #162 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #162 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #162 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #162 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #162 (line in Coconut source)
        if not _coconut_match_check_1:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            _coconut_match_set_name_file = _coconut_sentinel  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                file = _coconut_sentinel  #165 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #165 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_8  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)
                if _coconut_match_set_name_file is not _coconut_sentinel:  #165 (line in Coconut source)
                    file = _coconut_match_set_name_file  #165 (line in Coconut source)
            if _coconut_match_check_1 and not (file.seekable()):  #165 (line in Coconut source)
                _coconut_match_check_1 = False  #165 (line in Coconut source)

            if _coconut_match_check_1:  #165 (line in Coconut source)

                    if TYPE_CHECKING:  #165 (line in Coconut source)
                        assert file.seekable()  #165 (line in Coconut source)
                    pos = file.tell()  #166 (line in Coconut source)
                    c = file.read(1)  #167 (line in Coconut source)
                    file.seek(pos)  #168 (line in Coconut source)
                    return c  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            _coconut_match_set_name_file = _coconut_sentinel  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                file = _coconut_sentinel  #170 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #170 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_9  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                if _coconut_match_set_name_file is not _coconut_sentinel:  #170 (line in Coconut source)
                    file = _coconut_match_set_name_file  #170 (line in Coconut source)
            if _coconut_match_check_1 and not (_ahead.get(file)):  #170 (line in Coconut source)
                _coconut_match_check_1 = False  #170 (line in Coconut source)

            if _coconut_match_check_1:  #170 (line in Coconut source)

                    if TYPE_CHECKING:  #170 (line in Coconut source)
                        assert _ahead.get(file)  #170 (line in Coconut source)
                    return _ahead[file]  #170 (line in Coconut source)

        if not _coconut_match_check_1:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            _coconut_match_set_name_file = _coconut_sentinel  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                file = _coconut_sentinel  #171 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #171 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_10  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_1 = True  #171 (line in Coconut source)
            if _coconut_match_check_1:  #171 (line in Coconut source)
                if _coconut_match_set_name_file is not _coconut_sentinel:  #171 (line in Coconut source)
                    file = _coconut_match_set_name_file  #171 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(file, "peek")):  #171 (line in Coconut source)
                _coconut_match_check_1 = False  #171 (line in Coconut source)
# (as long as no text has been decoded from the pipe, its bytes can stay in its buffer)
            if _coconut_match_check_1:  #171 (line in Coconut source)

                    if TYPE_CHECKING:  #171 (line in Coconut source)
                        assert (hasattr)(file, "peek")  #171 (line in Coconut source)
                    return (bytes)(_coconut_iter_getitem(file.peek(1), _coconut.slice(None, 1)))  #171 (line in Coconut source)


        if not _coconut_match_check_1:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            _coconut_match_set_name_file = _coconut_sentinel  #173 (line in Coconut source)
            if TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #173 (line in Coconut source)
                file = _coconut_sentinel  #173 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #173 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_11  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_1 = True  #173 (line in Coconut source)
            if _coconut_match_check_1:  #173 (line in Coconut source)
                if _coconut_match_set_name_file is not _coconut_sentinel:  #173 (line in Coconut source)
                    file = _coconut_match_set_name_file  #173 (line in Coconut source)
            if _coconut_match_check_1 and not (file not in _ahead and not file.buffer.peek(1)):  #173 (line in Coconut source)
                _coconut_match_check_1 = False  #173 (line in Coconut source)

            if _coconut_match_check_1:  #173 (line in Coconut source)

                    if TYPE_CHECKING:  #173 (line in Coconut source)
                        assert file not in _ahead and not file.buffer.peek(1)  #173 (line in Coconut source)
                    return ""  #173 (line in Coconut source)

        if not _coconut_match_check_1:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #174 (line in Coconut source)
            _coconut_match_set_name_file = _coconut_sentinel  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #174 (line in Coconut source)
                file = _coconut_sentinel  #174 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #174 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_12  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_1 = True  #174 (line in Coconut source)
            if _coconut_match_check_1:  #174 (line in Coconut source)
                if _coconut_match_set_name_file is not _coconut_sentinel:  #174 (line in Coconut source)
                    file = _coconut_match_set_name_file  #174 (line in Coconut source)

            if _coconut_match_check_1:  #174 (line in Coconut source)

                    c = file.read(1)  #175 (line in Coconut source)
                    _ahead[file] = c  # NOQA (the lookahead of a file is part of its position)  #176 (line in Coconut source)
                    return c  #177 (line in Coconut source)



        if _coconut_match_check_1 is False:  #162 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _peek_char:', _coconut_match_args)  #162 (line in Coconut source)




if TYPE_CHECKING:  #180 (line in Coconut source)
    def _is_eof(file: T.Any) -> bool:  #180 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #180 (line in Coconut source)
else:  #180 (line in Coconut source)
    @_coconut_match_params('0 file', {"file": 'T.Any', "return": 'bool'})  #180 (line in Coconut source)
    def _is_eof(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #180 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #180 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #180 (line in Coconut source)
        if TYPE_CHECKING:  #180 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #180 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #180 (line in Coconut source)
        if not _coconut_match_check_2:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            _coconut_match_set_name_file = _coconut_sentinel  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                file = _coconut_sentinel  #182 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #182 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_13  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_2 = True  #182 (line in Coconut source)
            if _coconut_match_check_2:  #182 (line in Coconut source)
                if _coconut_match_set_name_file is not _coconut_sentinel:  #182 (line in Coconut source)
                    file = _coconut_match_set_name_file  #182 (line in Coconut source)
            if _coconut_match_check_2 and not (not file.seekable() and (hasattr)(file, "buffer") and file not in _ahead):  #182 (line in Coconut source)
                _coconut_match_check_2 = False  #182 (line in Coconut source)

            if _coconut_match_check_2:  #182 (line in Coconut source)

                    if TYPE_CHECKING:  #182 (line in Coconut source)
                        assert not file.seekable() and (hasattr)(file, "buffer") and file not in _ahead  #182 (line in Coconut source)
                    return not file.buffer.peek(1)  #182 (line in Coconut source)

        if not _coconut_match_check_2:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
            _coconut_match_set_name_file = _coconut_sentinel  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #183 (line in Coconut source)
                file = _coconut_sentinel  #183 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #183 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_14  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_2 = True  #183 (line in Coconut source)
            if _coconut_match_check_2:  #183 (line in Coconut source)
                if _coconut_match_set_name_file is not _coconut_sentinel:  #183 (line in Coconut source)
                    file = _coconut_match_set_name_file  #183 (line in Coconut source)

            if _coconut_match_check_2:  #183 (line in Coconut source)

                    return not _peek_char(file)  #183 (line in Coconut source)



        if _coconut_match_check_2 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_eof:', _coconut_match_args)  #180 (line in Coconut source)




@_coconut_tco  #186 (line in Coconut source)
def hIsEOF(handle: T.Any) -> IO[bool]:  #186 (line in Coconut source)
    """
    hIsEOF :: Handle -> IO Bool
    -- waits for input if there is none yet, as in Haskell
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _is_eof(_file(handle, "hIsEOF")))  #191 (line in Coconut source)


#: isEOF :: IO Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsEOF)  #186 (line in Coconut source)


isEOF: IO[bool] = hIsEOF(stdin)  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def hLookAhead(handle: T.Any) -> IO[str]:  #198 (line in Coconut source)
    """
    hLookAhead :: Handle -> IO Char
    -- the next character, without reading it
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _peek_char(_file(handle, "hLookAhead")) or _throw_eof("hLookAhead", handle))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hLookAhead)  #198 (line in Coconut source)


def _probe(file: T.Any) -> bool:  #206 (line in Coconut source)
    """Whether a pipe has input that's already been read into its buffers, which select can't see."""  #207 (line in Coconut source)
    _os.set_blocking(file.fileno(), False)  #208 (line in Coconut source)
    try:  #209 (line in Coconut source)
        return bool(_peek_char(file))  #210 (line in Coconut source)
    finally:  #211 (line in Coconut source)
        _os.set_blocking(file.fileno(), True)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_probe)  #206 (line in Coconut source)


def _selects(file: T.Any, timeout: _coconut.typing.Optional[float]) -> bool:  #215 (line in Coconut source)
    return bool(_select.select([file.fileno(),], [], [], timeout)[0])  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_selects)  #215 (line in Coconut source)


def _wait_for_input(handle: T.Any, timeout: _coconut.typing.Optional[float]) -> bool:  #218 (line in Coconut source)
    file = _file(handle, "hWaitForInput")  #219 (line in Coconut source)
    if (not file.seekable() and not _ahead.get(file) and not _selects(file, 0) and not _probe(file) and not _selects(file, timeout)):  #220 (line in Coconut source)
        return False  #227 (line in Coconut source)
    if _is_eof(file):  #228 (line in Coconut source)
        _throw_eof("hWaitForInput", handle)  #229 (line in Coconut source)
    return True  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_input)  #218 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def hWaitForInput(handle: T.Any, millis: int) -> IO[bool]:  #233 (line in Coconut source)
    """
    hWaitForInput :: Handle -> Int -> IO Bool
    -- waits up to millis milliseconds (or forever, if it's negative) for
    --  input, and returns whether there is any; raises an EOF error at the
    --  end of the input
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _wait_for_input(handle, None if millis < 0 else millis / 1000))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hWaitForInput)  #233 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def hReady(handle: T.Any) -> IO[bool]:  #243 (line in Coconut source)
    """
    hReady :: Handle -> IO Bool
    -- whether there's input that can be read without waiting
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(hWaitForInput)(handle, 0)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hReady)  #243 (line in Coconut source)


readFile_ = readFile  #251 (line in Coconut source)


# Writing:


@_coconut_tco  #257 (line in Coconut source)
def hPutStr(handle: T.Any, s: str) -> IO[Unit]:  #257 (line in Coconut source)
    """
    hPutStr :: Handle -> String -> IO ()
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(handle, s, "hPutStr"))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStr)  #257 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def hPutStrLn(handle: T.Any, s: str) -> IO[Unit]:  #264 (line in Coconut source)
    """
    hPutStrLn :: Handle -> String -> IO ()
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(handle, s + "\n")  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStrLn)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def hPutChar(handle: T.Any, c: str) -> IO[Unit]:  #271 (line in Coconut source)
    """
    hPutChar :: Handle -> Char -> IO ()
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(handle, c)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutChar)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def hPrint(handle: T.Any, x: T.Any) -> IO[Unit]:  #278 (line in Coconut source)
    """
    hPrint :: Show a => Handle -> a -> IO ()
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(hPutStrLn)(handle, show(x))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPrint)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def hFlush(handle: T.Any) -> IO[Unit]:  #285 (line in Coconut source)
    """
    hFlush :: Handle -> IO ()
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hFlush").flush() or ())  #289 (line in Coconut source)


# Buffering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hFlush)  #285 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def hSetBuffering(handle: T.Any, mode: BufferMode) -> IO[Unit]:  #295 (line in Coconut source)
    """
    hSetBuffering :: Handle -> BufferMode -> IO ()
    -- changes when what's written to a text handle reaches the file: at
    --  once, at the end of each line, or when the buffer fills up (Python
    --  chooses its size). Binary handles keep the buffering they have
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_buffering(_file(handle, "hSetBuffering"), mode))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetBuffering)  #295 (line in Coconut source)


def _set_buffering(file: T.Any, mode: BufferMode) -> Unit:  #305 (line in Coconut source)
    if (hasattr)(file, "reconfigure"):  #306 (line in Coconut source)
        file.reconfigure(line_buffering=(isinstance)(mode, LineBuffering), write_through=(isinstance)(mode, NoBuffering))  #307 (line in Coconut source)
    file.flush()  #308 (line in Coconut source)
    return ()  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_buffering)  #305 (line in Coconut source)


if TYPE_CHECKING:  #312 (line in Coconut source)
    def _get_buffering(file: T.Any) -> BufferMode:  #312 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #312 (line in Coconut source)
else:  #312 (line in Coconut source)
    @_coconut_match_params('0 file', {"file": 'T.Any', "return": 'BufferMode'})  #312 (line in Coconut source)
    def _get_buffering(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #312 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #312 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #312 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #312 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #312 (line in Coconut source)
        if TYPE_CHECKING:  #312 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #312 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #312 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #312 (line in Coconut source)
        if not _coconut_match_check_3:  #314 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #314 (line in Coconut source)
            _coconut_match_set_name_file = _coconut_sentinel  #314 (line in Coconut source)
            if TYPE_CHECKING:  #314 (line in Coconut source)
                file = _coconut_sentinel  #314 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #314 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_15  #314 (line in Coconut source)
                if not _coconut_match_kwargs:  #314 (line in Coconut source)
                    _coconut_match_check_3 = True  #314 (line in Coconut source)
            if _coconut_match_check_3:  #314 (line in Coconut source)
                if _coconut_match_set_name_file is not _coconut_sentinel:  #314 (line in Coconut source)
                    file = _coconut_match_set_name_file  #314 (line in Coconut source)
            if _coconut_match_check_3 and not (getattr(file, "write_through", False)):  #314 (line in Coconut source)
                _coconut_match_check_3 = False  #314 (line in Coconut source)

            if _coconut_match_check_3:  #314 (line in Coconut source)

                    if TYPE_CHECKING:  #314 (line in Coconut source)
                        assert getattr(file, "write_through", False)  #314 (line in Coconut source)
                    return NoBuffering()  #314 (line in Coconut source)

        if not _coconut_match_check_3:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #315 (line in Coconut source)
            _coconut_match_set_name_file = _coconut_sentinel  #315 (line in Coconut source)
            if TYPE_CHECKING:  #315 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #315 (line in Coconut source)
                file = _coconut_sentinel  #315 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #315 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_16  #315 (line in Coconut source)
                if not _coconut_match_kwargs:  #315 (line in Coconut source)
                    _coconut_match_check_3 = True  #315 (line in Coconut source)
            if _coconut_match_check_3:  #315 (line in Coconut source)
                if _coconut_match_set_name_file is not _coconut_sentinel:  #315 (line in Coconut source)
                    file = _coconut_match_set_name_file  #315 (line in Coconut source)
            if _coconut_match_check_3 and not (getattr(file, "line_buffering", False)):  #315 (line in Coconut source)
                _coconut_match_check_3 = False  #315 (line in Coconut source)

            if _coconut_match_check_3:  #315 (line in Coconut source)

                    if TYPE_CHECKING:  #315 (line in Coconut source)
                        assert getattr(file, "line_buffering", False)  #315 (line in Coconut source)
                    return LineBuffering()  #315 (line in Coconut source)

        if not _coconut_match_check_3:  #316 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #316 (line in Coconut source)
            if TYPE_CHECKING:  #316 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #316 (line in Coconut source)
            if _coconut_match_args_len == 1:  #316 (line in Coconut source)
                if not _coconut_match_kwargs:  #316 (line in Coconut source)
                    _coconut_match_check_3 = True  #316 (line in Coconut source)

            if _coconut_match_check_3:  #316 (line in Coconut source)

                    return BlockBuffering(nothing)  #316 (line in Coconut source)



        if _coconut_match_check_3 is False:  #312 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_buffering:', _coconut_match_args)  #312 (line in Coconut source)




@_coconut_tco  #319 (line in Coconut source)
def hGetBuffering(handle: T.Any) -> IO[BufferMode]:  #319 (line in Coconut source)
    """
    hGetBuffering :: Handle -> IO BufferMode
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_buffering(_file(handle, "hGetBuffering")))  #323 (line in Coconut source)


# Seeking and file sizes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetBuffering)  #319 (line in Coconut source)


class _coconut_union_SeekMode(_coconut.union_base):  #329 (line in Coconut source)
    """
    data SeekMode = AbsoluteSeek | RelativeSeek | SeekFromEnd
    """  #332 (line in Coconut source)
    __slots__ = ()  #329 (line in Coconut source)
    if TYPE_CHECKING:  #329 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AbsoluteSeek], _coconut.typing.Type[RelativeSeek], _coconut.typing.Type[SeekFromEnd]], ...]]'  #329 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SeekMode]]'  #329 (line in Coconut source)
    else:  #329 (line in Coconut source)
        _coconut_union_variants = ('AbsoluteSeek', 'RelativeSeek', 'SeekFromEnd')  #329 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SeekMode'))(_coconut_union_SeekMode)  #329 (line in Coconut source)
class AbsoluteSeek(_coconut_union_SeekMode, _coconut.collections.namedtuple("AbsoluteSeek", ()), _coconut.union_variant):  #333 (line in Coconut source)
    __slots__ = ()  #333 (line in Coconut source)
    _coconut_is_data = True  #333 (line in Coconut source)
    __match_args__ = ()  #333 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #333 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #333 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #333 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #333 (line in Coconut source)
    def __eq__(self, other):  #333 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #333 (line in Coconut source)
    def __hash__(self):  #333 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #333 (line in Coconut source)
    if not TYPE_CHECKING:  #333 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #333 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #333 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #333 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #333 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #333 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #333 (line in Coconut source)

class RelativeSeek(_coconut_union_SeekMode, _coconut.collections.namedtuple("RelativeSeek", ()), _coconut.union_variant):  #334 (line in Coconut source)
    __slots__ = ()  #334 (line in Coconut source)
    _coconut_is_data = True  #334 (line in Coconut source)
    __match_args__ = ()  #334 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #334 (line in Coconut source)
    def __eq__(self, other):  #334 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #334 (line in Coconut source)
    def __hash__(self):  #334 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #334 (line in Coconut source)
    if not TYPE_CHECKING:  #334 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #334 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #334 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #334 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #334 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #334 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #334 (line in Coconut source)

class SeekFromEnd(_coconut_union_SeekMode, _coconut.collections.namedtuple("SeekFromEnd", ()), _coconut.union_variant):  #335 (line in Coconut source)
    __slots__ = ()  #335 (line in Coconut source)
    _coconut_is_data = True  #335 (line in Coconut source)
    __match_args__ = ()  #335 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #335 (line in Coconut source)
    def __eq__(self, other):  #335 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #335 (line in Coconut source)
    def __hash__(self):  #335 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #335 (line in Coconut source)
    if not TYPE_CHECKING:  #335 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #335 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #335 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #335 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #335 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #335 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #335 (line in Coconut source)



if TYPE_CHECKING:  #329 (line in Coconut source)
    SeekMode = AbsoluteSeek | RelativeSeek | SeekFromEnd  #329 (line in Coconut source)
else:  #329 (line in Coconut source)
    _coconut_union_SeekMode.__union_variants__ = (AbsoluteSeek, RelativeSeek, SeekFromEnd)  #329 (line in Coconut source)
    _coconut_union_SeekMode.__union__ = _coconut_union_SeekMode  #329 (line in Coconut source)
    SeekMode = _coconut_union_SeekMode  #329 (line in Coconut source)

@_coconut_tco  #338 (line in Coconut source)
def hTell(handle: T.Any) -> IO[int]:  #338 (line in Coconut source)
    """
    hTell :: Handle -> IO Integer
    -- the position in the file, in bytes for a binary handle; for a text
    --  handle, what it's for is to be given back to hSeek
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hTell").tell())  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hTell)  #338 (line in Coconut source)


def _end_of(file: T.Any) -> int:  #347 (line in Coconut source)
    """The position of the end of file, leaving file where it was."""  #348 (line in Coconut source)
    pos = file.tell()  #349 (line in Coconut source)
    end = file.seek(0, _os.SEEK_END)  #350 (line in Coconut source)
    file.seek(pos)  #351 (line in Coconut source)
    return end  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end_of)  #347 (line in Coconut source)


if TYPE_CHECKING:  #355 (line in Coconut source)
    def _seek_target(file: T.Any, mode: SeekMode, offset: int) -> int:  #355 (line in Coconut source)
        """The absolute position to seek to (Python only seeks relatively in binary files)."""  #355 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #355 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(file: T.Any, mode: SeekMode, offset: int) -> None:  #355 (line in Coconut source)
        if _coconut.isinstance(mode, AbsoluteSeek) or _coconut.isinstance(mode, RelativeSeek) or _coconut.isinstance(mode, SeekFromEnd):  #355 (line in Coconut source)
            pass  #355 (line in Coconut source)
        else:  #355 (line in Coconut source)
            _coconut.match_must_be_total(mode)  #355 (line in Coconut source)

else:  #355 (line in Coconut source)
    @_coconut_match_params('2 file, mode, offset', {"file": 'T.Any', "mode": 'SeekMode', "offset": 'int', "return": 'int'})  #355 (line in Coconut source)
    def _seek_target(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #355 (line in Coconut source)
        """The absolute position to seek to (Python only seeks relatively in binary files)."""  #355 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #355 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #355 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #355 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #355 (line in Coconut source)
        if TYPE_CHECKING:  #355 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #355 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #355 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #355 (line in Coconut source)
        if not _coconut_match_check_4:  #358 (line in Coconut source)
            if not TYPE_CHECKING:  #358 (line in Coconut source)
                _coconut_case_fact_1 = (2 <= _coconut_match_args_len <= 3)  #358 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[1], AbsoluteSeek)):  #358 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #358 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #358 (line in Coconut source)
                if TYPE_CHECKING:  #358 (line in Coconut source)
                    offset = _coconut_sentinel  #358 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("offset" in _coconut_match_kwargs)):  #358 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #358 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("offset")  #358 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, AbsoluteSeek):  #358 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_17, AbsoluteSeek, 'AbsoluteSeek', 0)  #358 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_18  #358 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #358 (line in Coconut source)
                            if not _coconut_match_kwargs:  #358 (line in Coconut source)
                                _coconut_match_check_4 = True  #358 (line in Coconut source)
                if _coconut_match_check_4:  #358 (line in Coconut source)
                    if _coconut_match_set_name_offset is not _coconut_sentinel:  #358 (line in Coconut source)
                        offset = _coconut_match_set_name_offset  #358 (line in Coconut source)

            if _coconut_match_check_4:  #358 (line in Coconut source)

                    return offset  #358 (line in Coconut source)

        if not _coconut_match_check_4:  #359 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[1], RelativeSeek)):  #359 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #359 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #359 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #359 (line in Coconut source)
                if TYPE_CHECKING:  #359 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #359 (line in Coconut source)
                    file = _coconut_sentinel  #359 (line in Coconut source)
                    offset = _coconut_sentinel  #359 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("file" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("offset" in _coconut_match_kwargs)):  #359 (line in Coconut source)
                    _coconut_match_set_name_file = _coconut_match_args[0]  #359 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1]  #359 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("offset")  #359 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, RelativeSeek):  #359 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_20, RelativeSeek, 'RelativeSeek', 0)  #359 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_21  #359 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #359 (line in Coconut source)
                            if not _coconut_match_kwargs:  #359 (line in Coconut source)
                                _coconut_match_check_4 = True  #359 (line in Coconut source)
                if _coconut_match_check_4:  #359 (line in Coconut source)
                    if _coconut_match_set_name_file is not _coconut_sentinel:  #359 (line in Coconut source)
                        file = _coconut_match_set_name_file  #359 (line in Coconut source)
                    if _coconut_match_set_name_offset is not _coconut_sentinel:  #359 (line in Coconut source)
                        offset = _coconut_match_set_name_offset  #359 (line in Coconut source)

            if _coconut_match_check_4:  #359 (line in Coconut source)

                    return file.tell() + offset  #359 (line in Coconut source)

        if not _coconut_match_check_4:  #360 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[1], SeekFromEnd)):  #360 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #360 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #360 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #360 (line in Coconut source)
                if TYPE_CHECKING:  #360 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #360 (line in Coconut source)
                    file = _coconut_sentinel  #360 (line in Coconut source)
                    offset = _coconut_sentinel  #360 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("file" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("offset" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                    _coconut_match_set_name_file = _coconut_match_args[0]  #360 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #360 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("offset")  #360 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, SeekFromEnd):  #360 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_23, SeekFromEnd, 'SeekFromEnd', 0)  #360 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_24  #360 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #360 (line in Coconut source)
                            if not _coconut_match_kwargs:  #360 (line in Coconut source)
                                _coconut_match_check_4 = True  #360 (line in Coconut source)
                if _coconut_match_check_4:  #360 (line in Coconut source)
                    if _coconut_match_set_name_file is not _coconut_sentinel:  #360 (line in Coconut source)
                        file = _coconut_match_set_name_file  #360 (line in Coconut source)
                    if _coconut_match_set_name_offset is not _coconut_sentinel:  #360 (line in Coconut source)
                        offset = _coconut_match_set_name_offset  #360 (line in Coconut source)

            if _coconut_match_check_4:  #360 (line in Coconut source)

                    return _end_of(file) + offset  #360 (line in Coconut source)



        if _coconut_match_check_4 is False:  #355 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _seek_target:', _coconut_match_args)  #355 (line in Coconut source)




def _seek(handle: T.Any, mode: SeekMode, offset: int) -> Unit:  #363 (line in Coconut source)
    file = _file(handle, "hSeek")  #364 (line in Coconut source)
    target = _seek_target(file, mode, offset)  #365 (line in Coconut source)
    if target < 0:  #366 (line in Coconut source)
        raise _io_error(InvalidArgument(), "hSeek", "negative position", handle)  #367 (line in Coconut source)
    file.seek(target)  #368 (line in Coconut source)
    return ()  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seek)  #363 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def hSeek(handle: T.Any, mode: SeekMode, offset: int) -> IO[Unit]:  #372 (line in Coconut source)
    """
    hSeek :: Handle -> SeekMode -> Integer -> IO ()
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _seek(handle, mode, offset))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSeek)  #372 (line in Coconut source)


class HandlePosn(_coconut.typing.NamedTuple("HandlePosn", [("handle", 'T.Any'), ("position", 'int')])):  #379 (line in Coconut source)
    """
    data HandlePosn
    -- a position in a file, from hGetPosn, that hSetPosn returns to
    """  #383 (line in Coconut source)
    __slots__ = ()  #379 (line in Coconut source)
    _coconut_is_data = True  #379 (line in Coconut source)
    __match_args__ = ('handle', 'position')  #379 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #379 (line in Coconut source)
    def __eq__(self, other):  #379 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #379 (line in Coconut source)
    def __hash__(self):  #379 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #379 (line in Coconut source)
    if not TYPE_CHECKING:  #379 (line in Coconut source)
        handle: T.Any  #379 (line in Coconut source)
        position: int  #379 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #379 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #379 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #379 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #379 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #379 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handle, position,) = _coconut.data_field_getters(2)  #379 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #379 (line in Coconut source)

    def __show__(self) -> str:  #384 (line in Coconut source)
        return "{_coconut_format_0!r} at position {_coconut_format_1}".format(_coconut_format_0=(self.handle), _coconut_format_1=(self.position))  #384 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handle', 'position'))  #384 (line in Coconut source)

@_coconut_tco  #387 (line in Coconut source)
def hGetPosn(handle: T.Any) -> IO[HandlePosn]:  #387 (line in Coconut source)
    """
    hGetPosn :: Handle -> IO HandlePosn
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: HandlePosn(handle, _file(handle, "hGetPosn").tell()))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetPosn)  #387 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def hSetPosn(posn: HandlePosn) -> IO[Unit]:  #394 (line in Coconut source)
    """
    hSetPosn :: HandlePosn -> IO ()
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(hSeek)(posn.handle, AbsoluteSeek(), posn.position)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetPosn)  #394 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def _file_size(file: T.Any) -> int:  #401 (line in Coconut source)
    file.flush()  #402 (line in Coconut source)
    return _coconut_tail_call_of(_end_of)(file)  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_size)  #401 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def hFileSize(handle: T.Any) -> IO[int]:  #406 (line in Coconut source)
    """
    hFileSize :: Handle -> IO Integer
    -- in bytes
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file_size(_file(handle, "hFileSize")))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hFileSize)  #406 (line in Coconut source)


def _set_file_size(file: T.Any, size: int) -> Unit:  #414 (line in Coconut source)
    file.flush()  #415 (line in Coconut source)
    file.truncate(size)  #416 (line in Coconut source)
    return ()  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_file_size)  #414 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def hSetFileSize(handle: T.Any, size: int) -> IO[Unit]:  #420 (line in Coconut source)
    """
    hSetFileSize :: Handle -> Integer -> IO ()
    -- truncates the file, or extends it with zero bytes
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_file_size(_file(handle, "hSetFileSize"), size))  #425 (line in Coconut source)


# Properties of handles:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetFileSize)  #420 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def _closed(handle: T.Any) -> bool:  #431 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(handle, "closed", False)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #431 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def hIsOpen(handle: T.Any) -> IO[bool]:  #434 (line in Coconut source)
    """
    hIsOpen :: Handle -> IO Bool
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: not _closed(handle))  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsOpen)  #434 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def hIsClosed(handle: T.Any) -> IO[bool]:  #441 (line in Coconut source)
    """
    hIsClosed :: Handle -> IO Bool
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _closed(handle))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsClosed)  #441 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def hIsReadable(handle: T.Any) -> IO[bool]:  #448 (line in Coconut source)
    """
    hIsReadable :: Handle -> IO Bool
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsReadable").readable())  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsReadable)  #448 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def hIsWritable(handle: T.Any) -> IO[bool]:  #455 (line in Coconut source)
    """
    hIsWritable :: Handle -> IO Bool
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsWritable").writable())  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsWritable)  #455 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def hIsSeekable(handle: T.Any) -> IO[bool]:  #462 (line in Coconut source)
    """
    hIsSeekable :: Handle -> IO Bool
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsSeekable").seekable())  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsSeekable)  #462 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def hIsTerminalDevice(handle: T.Any) -> IO[bool]:  #469 (line in Coconut source)
    """
    hIsTerminalDevice :: Handle -> IO Bool
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsTerminalDevice").isatty())  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsTerminalDevice)  #469 (line in Coconut source)


if TYPE_CHECKING:  #476 (line in Coconut source)
    def _show_buffering(mode: BufferMode) -> str:  #476 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #476 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(mode: BufferMode) -> None:  #476 (line in Coconut source)
        if _coconut.isinstance(mode, NoBuffering) or _coconut.isinstance(mode, LineBuffering) or _coconut.isinstance(mode, BlockBuffering):  #476 (line in Coconut source)
            pass  #476 (line in Coconut source)
        else:  #476 (line in Coconut source)
            _coconut.match_must_be_total(mode)  #476 (line in Coconut source)

else:  #476 (line in Coconut source)
    @_coconut_match_params('1 mode', {"mode": 'BufferMode', "return": 'str'})  #476 (line in Coconut source)
    def _show_buffering(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #476 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #476 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #476 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #476 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #476 (line in Coconut source)
        if TYPE_CHECKING:  #476 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #476 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #476 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #476 (line in Coconut source)
        if not _coconut_match_check_5:  #478 (line in Coconut source)
            if not TYPE_CHECKING:  #478 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut_match_args_len == 1)  #478 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], NoBuffering)):  #478 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #478 (line in Coconut source)
                if _coconut_match_args_len == 1:  #478 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #478 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, NoBuffering):  #478 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_26, NoBuffering, 'NoBuffering', 0)  #478 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #478 (line in Coconut source)
                            if not _coconut_match_kwargs:  #478 (line in Coconut source)
                                _coconut_match_check_5 = True  #478 (line in Coconut source)

            if _coconut_match_check_5:  #478 (line in Coconut source)

                    return "none"  #478 (line in Coconut source)

        if not _coconut_match_check_5:  #479 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], LineBuffering)):  #479 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #479 (line in Coconut source)
                if TYPE_CHECKING:  #479 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #479 (line in Coconut source)
                if _coconut_match_args_len == 1:  #479 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #479 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, LineBuffering):  #479 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_match_temp_28, LineBuffering, 'LineBuffering', 0)  #479 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #479 (line in Coconut source)
                            if not _coconut_match_kwargs:  #479 (line in Coconut source)
                                _coconut_match_check_5 = True  #479 (line in Coconut source)

            if _coconut_match_check_5:  #479 (line in Coconut source)

                    return "line"  #479 (line in Coconut source)

        if not _coconut_match_check_5:  #480 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], BlockBuffering)):  #480 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #480 (line in Coconut source)
                if TYPE_CHECKING:  #480 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #480 (line in Coconut source)
                if _coconut_match_args_len == 1:  #480 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #480 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, BlockBuffering):  #480 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, BlockBuffering, 'BlockBuffering', 1)  #480 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #480 (line in Coconut source)
                            if not _coconut_match_kwargs:  #480 (line in Coconut source)
                                _coconut_match_check_5 = True  #480 (line in Coconut source)

            if _coconut_match_check_5:  #480 (line in Coconut source)

                    return "block (default)"  #480 (line in Coconut source)



        if _coconut_match_check_5 is False:  #476 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_buffering:', _coconut_match_args)  #476 (line in Coconut source)




if TYPE_CHECKING:  #483 (line in Coconut source)
    def _show_handle(handle: T.Any) -> str:  #483 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #483 (line in Coconut source)
else:  #483 (line in Coconut source)
    @_coconut_match_params('0 handle', {"handle": 'T.Any', "return": 'str'})  #483 (line in Coconut source)
    def _show_handle(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #483 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #483 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #483 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #483 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #483 (line in Coconut source)
        if TYPE_CHECKING:  #483 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #483 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #483 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #483 (line in Coconut source)
        if not _coconut_match_check_6:  #485 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #485 (line in Coconut source)
            _coconut_match_set_name_handle = _coconut_sentinel  #485 (line in Coconut source)
            if TYPE_CHECKING:  #485 (line in Coconut source)
                handle = _coconut_sentinel  #485 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)):  #485 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #485 (line in Coconut source)
                if (_closed)(_coconut_match_temp_32):  #485 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_temp_32  #485 (line in Coconut source)
                    if not _coconut_match_kwargs:  #485 (line in Coconut source)
                        _coconut_match_check_6 = True  #485 (line in Coconut source)
            if _coconut_match_check_6:  #485 (line in Coconut source)
                if _coconut_match_set_name_handle is not _coconut_sentinel:  #485 (line in Coconut source)
                    handle = _coconut_match_set_name_handle  #485 (line in Coconut source)

            if _coconut_match_check_6:  #485 (line in Coconut source)

                    return "{{loc={_coconut_format_0},type=closed}}".format(_coconut_format_0=(_location(handle)))  #485 (line in Coconut source)

        if not _coconut_match_check_6:  #486 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #486 (line in Coconut source)
            _coconut_match_set_name_handle = _coconut_sentinel  #486 (line in Coconut source)
            if TYPE_CHECKING:  #486 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #486 (line in Coconut source)
                handle = _coconut_sentinel  #486 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)):  #486 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #486 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_temp_33  #486 (line in Coconut source)
                if not _coconut_match_kwargs:  #486 (line in Coconut source)
                    _coconut_match_check_6 = True  #486 (line in Coconut source)
            if _coconut_match_check_6:  #486 (line in Coconut source)
                if _coconut_match_set_name_handle is not _coconut_sentinel:  #486 (line in Coconut source)
                    handle = _coconut_match_set_name_handle  #486 (line in Coconut source)

            if _coconut_match_check_6:  #486 (line in Coconut source)

                    _coconut_where_access_0 = " and ".join((kind for kind in ("readable", "writable") if getattr(handle, kind)()))  #488 (line in Coconut source)


                    return "{{loc={_coconut_format_0},type={_coconut_format_1},buffering={_coconut_format_2}}}".format(_coconut_format_0=(_location(handle)), _coconut_format_1=(_coconut_where_access_0), _coconut_format_2=(_show_buffering(_get_buffering(handle))))  #487 (line in Coconut source)


        if _coconut_match_check_6 is False:  #483 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_handle:', _coconut_match_args)  #483 (line in Coconut source)




def _location(handle: T.Any) -> str:  #487 (line in Coconut source)
    return (repr(handle) if (isinstance)(handle, _StdHandle) else str(getattr(handle, "name", handle)))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_location)  #491 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def hShow(handle: T.Any) -> IO[str]:  #496 (line in Coconut source)
    """
    hShow :: Handle -> IO String
    -- describes the handle's current state, for debugging
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _show_handle(handle))  #501 (line in Coconut source)


# Text encodings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hShow)  #496 (line in Coconut source)


class TextEncoding(_coconut.typing.NamedTuple("TextEncoding", [("textEncodingName", 'str'), ("codec", 'str'), ("errors", 'str')])):  #507 (line in Coconut source)
    """
    data TextEncoding
    -- how a text handle's characters are stored as bytes: a name, the
    --  Python codec it stands for, and what to do with characters that it
    --  can't encode or decode
    """  #513 (line in Coconut source)
    __slots__ = ()  #507 (line in Coconut source)
    _coconut_is_data = True  #507 (line in Coconut source)
    __match_args__ = ('textEncodingName', 'codec', 'errors')  #507 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #507 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #507 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #507 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #507 (line in Coconut source)
    def __eq__(self, other):  #507 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #507 (line in Coconut source)
    def __hash__(self):  #507 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #507 (line in Coconut source)
    if not TYPE_CHECKING:  #507 (line in Coconut source)
        textEncodingName: str  #507 (line in Coconut source)
        codec: str  #507 (line in Coconut source)
        errors: str  #507 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #507 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #507 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #507 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #507 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #507 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (textEncodingName, codec, errors,) = _coconut.data_field_getters(3)  #507 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #507 (line in Coconut source)
    def __new__(cls, textEncodingName: str, codec: str, errors: str="strict"):  #507 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (textEncodingName, codec, errors))  #507 (line in Coconut source)
    if not TYPE_CHECKING:  #507 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #507 (line in Coconut source)
        _field_defaults = {"errors": __new__.__defaults__[0]}  #507 (line in Coconut source)

    def __show__(self) -> str:  #514 (line in Coconut source)
        return self.textEncodingName  #514 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('textEncodingName', 'codec', 'errors'))  #514 (line in Coconut source)

latin1 = TextEncoding("ISO-8859-1", "latin-1")  #517 (line in Coconut source)
utf8 = TextEncoding("UTF-8", "utf-8")  #518 (line in Coconut source)
utf8_bom = TextEncoding("UTF-8BOM", "utf-8-sig")  #519 (line in Coconut source)
utf16 = TextEncoding("UTF-16", "utf-16")  #520 (line in Coconut source)
utf16le = TextEncoding("UTF-16LE", "utf-16-le")  #521 (line in Coconut source)
utf16be = TextEncoding("UTF-16BE", "utf-16-be")  #522 (line in Coconut source)
utf32 = TextEncoding("UTF-32", "utf-32")  #523 (line in Coconut source)
utf32le = TextEncoding("UTF-32LE", "utf-32-le")  #524 (line in Coconut source)
utf32be = TextEncoding("UTF-32BE", "utf-32-be")  #525 (line in Coconut source)
#: -- each character is one byte
char8 = TextEncoding("binary", "latin-1")  #527 (line in Coconut source)
#: -- the encoding that openFile and readFile use
localeEncoding = (lambda codec: TextEncoding(codec, codec))(_locale.getpreferredencoding(False))  #529 (line in Coconut source)

#: GHC's suffixes for encoding names, as Python's error handlers
_error_suffixes: T.Dict[str, str] = {"": "strict", "IGNORE": "ignore", "TRANSLIT": "replace", "ROUNDTRIP": "surrogateescape"}  #532 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #532 (line in Coconut source)


def _make_encoding(name: str) -> TextEncoding:  #540 (line in Coconut source)
    codec, _, suffix = name.partition("//")  #541 (line in Coconut source)
    if suffix not in _error_suffixes or safe_call("".encode, codec).error is not None:  #542 (line in Coconut source)
        raise _io_error(InvalidArgument(), "mkTextEncoding", "unknown encoding: {_coconut_format_0}".format(_coconut_format_0=(name)))  #543 (line in Coconut source)
    return TextEncoding(name, codec, _error_suffixes[suffix])  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_encoding)  #540 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def mkTextEncoding(name: str) -> IO[TextEncoding]:  #547 (line in Coconut source)
    """
    mkTextEncoding :: String -> IO TextEncoding
    -- the encoding called name, which can end in //IGNORE (to skip invalid
    --  characters), //TRANSLIT (to replace them), or //ROUNDTRIP
    """  #552 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _make_encoding(name))  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkTextEncoding)  #547 (line in Coconut source)


if TYPE_CHECKING:  #556 (line in Coconut source)
    def _reconfigure(handle: T.Any, location: str, **options: T.Any) -> Unit:  #556 (line in Coconut source)
        """Changes how a text handle translates text (which Python doesn't allow after reading from it)."""  #556 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #556 (line in Coconut source)
else:  #556 (line in Coconut source)
    @_coconut_match_params('0 handle, location, **options', {"handle": 'T.Any', "location": 'str', "options": 'T.Any', "return": 'Unit'})  #556 (line in Coconut source)
    def _reconfigure(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #556 (line in Coconut source)
        """Changes how a text handle translates text (which Python doesn't allow after reading from it)."""  #556 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #556 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #556 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #556 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #556 (line in Coconut source)
        if TYPE_CHECKING:  #556 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #556 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #556 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #556 (line in Coconut source)
        if not _coconut_match_check_7:  #559 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #559 (line in Coconut source)
            _coconut_match_set_name_handle = _coconut_sentinel  #559 (line in Coconut source)
            _coconut_match_set_name_location = _coconut_sentinel  #559 (line in Coconut source)
            if TYPE_CHECKING:  #559 (line in Coconut source)
                handle = _coconut_sentinel  #559 (line in Coconut source)
                location = _coconut_sentinel  #559 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("location" in _coconut_match_kwargs)):  #559 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #559 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("location")  #559 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_temp_34  #559 (line in Coconut source)
                _coconut_match_set_name_location = _coconut_match_temp_35  #559 (line in Coconut source)
                _coconut_match_check_7 = True  #559 (line in Coconut source)
            if _coconut_match_check_7:  #559 (line in Coconut source)
                if _coconut_match_set_name_handle is not _coconut_sentinel:  #559 (line in Coconut source)
                    handle = _coconut_match_set_name_handle  #559 (line in Coconut source)
                if _coconut_match_set_name_location is not _coconut_sentinel:  #559 (line in Coconut source)
                    location = _coconut_match_set_name_location  #559 (line in Coconut source)
            if _coconut_match_check_7 and not (not (hasattr)(_file(handle, location), "reconfigure")):  #559 (line in Coconut source)
                _coconut_match_check_7 = False  #559 (line in Coconut source)

            if _coconut_match_check_7:  #559 (line in Coconut source)

                    if TYPE_CHECKING:  #559 (line in Coconut source)
                        assert not (hasattr)(_file(handle, location), "reconfigure")  #559 (line in Coconut source)
                    raise _io_error(UnsupportedOperation(), location, "not a text file handle", handle)  #560 (line in Coconut source)

        if not _coconut_match_check_7:  #561 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #561 (line in Coconut source)
            _coconut_match_set_name_handle = _coconut_sentinel  #561 (line in Coconut source)
            _coconut_match_set_name_location = _coconut_sentinel  #561 (line in Coconut source)
            _coconut_match_set_name_options = _coconut_sentinel  #561 (line in Coconut source)
            if TYPE_CHECKING:  #561 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #561 (line in Coconut source)
                handle = _coconut_sentinel  #561 (line in Coconut source)
                location = _coconut_sentinel  #561 (line in Coconut source)
                options = _coconut_sentinel  #561 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("location" in _coconut_match_kwargs)):  #561 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #561 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("location")  #561 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_temp_36  #561 (line in Coconut source)
                _coconut_match_set_name_location = _coconut_match_temp_37  #561 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_kwargs  #561 (line in Coconut source)
                _coconut_match_check_7 = True  #561 (line in Coconut source)
            if _coconut_match_check_7:  #561 (line in Coconut source)
                if _coconut_match_set_name_handle is not _coconut_sentinel:  #561 (line in Coconut source)
                    handle = _coconut_match_set_name_handle  #561 (line in Coconut source)
                if _coconut_match_set_name_location is not _coconut_sentinel:  #561 (line in Coconut source)
                    location = _coconut_match_set_name_location  #561 (line in Coconut source)
                if _coconut_match_set_name_options is not _coconut_sentinel:  #561 (line in Coconut source)
                    options = _coconut_match_set_name_options  #561 (line in Coconut source)

            if _coconut_match_check_7:  #561 (line in Coconut source)

                    return (() if (__coconut_none_coalesce_0__ := _file(handle, location).reconfigure(**options)) is None else __coconut_none_coalesce_0__)  #561 (line in Coconut source)



        if _coconut_match_check_7 is False:  #556 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reconfigure:', _coconut_match_args)  #556 (line in Coconut source)




@_coconut_tco  #564 (line in Coconut source)
def hSetEncoding(handle: T.Any, encoding: TextEncoding) -> IO[Unit]:  #564 (line in Coconut source)
    """
    hSetEncoding :: Handle -> TextEncoding -> IO ()
    -- (Python only allows this before anything is read from the handle)
    """  #568 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _reconfigure(handle, "hSetEncoding", encoding=encoding.codec, errors=encoding.errors))  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetEncoding)  #564 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def _get_encoding(file: T.Any) -> Maybe[TextEncoding]:  #572 (line in Coconut source)
    codec = getattr(file, "encoding", None)  #573 (line in Coconut source)
    if codec is None:  #574 (line in Coconut source)
        return nothing  #574 (line in Coconut source)
    return _coconut_tail_call_of(Just)(TextEncoding(codec, codec, file.errors or "strict"))  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_encoding)  #572 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def hGetEncoding(handle: T.Any) -> IO[Maybe[TextEncoding]]:  #577 (line in Coconut source)
    """
    hGetEncoding :: Handle -> IO (Maybe TextEncoding)
    -- Nothing for a binary handle
    """  #581 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_encoding(_file(handle, "hGetEncoding")))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetEncoding)  #577 (line in Coconut source)


@_coconut_tco  #585 (line in Coconut source)
def hSetBinaryMode(handle: T.Any, binary: bool) -> IO[Unit]:  #585 (line in Coconut source)
    """
    hSetBinaryMode :: Handle -> Bool -> IO ()
    -- in binary mode, a text handle's characters are its bytes, and
    --  newlines aren't translated
    """  #590 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (_reconfigure(handle, "hSetBinaryMode", encoding=char8.codec, errors="strict", newline="") if binary else _reconfigure(handle, "hSetBinaryMode", encoding=localeEncoding.codec, errors="strict", newline=None)))  #591 (line in Coconut source)


# Newlines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetBinaryMode)  #585 (line in Coconut source)


class _coconut_union_Newline(_coconut.union_base):  #600 (line in Coconut source)
    """
    data Newline = LF | CRLF
    """  #603 (line in Coconut source)
    __slots__ = ()  #600 (line in Coconut source)
    if TYPE_CHECKING:  #600 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LF], _coconut.typing.Type[CRLF]], ...]]'  #600 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Newline]]'  #600 (line in Coconut source)
    else:  #600 (line in Coconut source)
        _coconut_union_variants = ('LF', 'CRLF')  #600 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Newline'))(_coconut_union_Newline)  #600 (line in Coconut source)
class LF(_coconut_union_Newline, _coconut.collections.namedtuple("LF", ()), _coconut.union_variant):  #604 (line in Coconut source)
    __slots__ = ()  #604 (line in Coconut source)
    _coconut_is_data = True  #604 (line in Coconut source)
    __match_args__ = ()  #604 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #604 (line in Coconut source)
    def __eq__(self, other):  #604 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #604 (line in Coconut source)
    def __hash__(self):  #604 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #604 (line in Coconut source)
    if not TYPE_CHECKING:  #604 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #604 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #604 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #604 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #604 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #604 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #604 (line in Coconut source)

class CRLF(_coconut_union_Newline, _coconut.collections.namedtuple("CRLF", ()), _coconut.union_variant):  #605 (line in Coconut source)
    __slots__ = ()  #605 (line in Coconut source)
    _coconut_is_data = True  #605 (line in Coconut source)
    __match_args__ = ()  #605 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #605 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #605 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #605 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #605 (line in Coconut source)
    def __eq__(self, other):  #605 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #605 (line in Coconut source)
    def __hash__(self):  #605 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #605 (line in Coconut source)
    if not TYPE_CHECKING:  #605 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #605 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #605 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #605 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #605 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #605 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #605 (line in Coconut source)



if TYPE_CHECKING:  #600 (line in Coconut source)
    Newline = LF | CRLF  #600 (line in Coconut source)
else:  #600 (line in Coconut source)
    _coconut_union_Newline.__union_variants__ = (LF, CRLF)  #600 (line in Coconut source)
    _coconut_union_Newline.__union__ = _coconut_union_Newline  #600 (line in Coconut source)
    Newline = _coconut_union_Newline  #600 (line in Coconut source)

class NewlineMode(_coconut.typing.NamedTuple("NewlineMode", [("inputNL", 'Newline'), ("outputNL", 'Newline')])):  #608 (line in Coconut source)
    """
    data NewlineMode = NewlineMode {inputNL :: Newline, outputNL :: Newline}
    -- which newlines in a file "\n" stands for, when reading and writing
    """  #612 (line in Coconut source)


    __slots__ = ()  #608 (line in Coconut source)
    _coconut_is_data = True  #608 (line in Coconut source)
    __match_args__ = ('inputNL', 'outputNL')  #608 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #608 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #608 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #608 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #608 (line in Coconut source)
    def __eq__(self, other):  #608 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #608 (line in Coconut source)
    def __hash__(self):  #608 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #608 (line in Coconut source)
    if not TYPE_CHECKING:  #608 (line in Coconut source)
        inputNL: Newline  #608 (line in Coconut source)
        outputNL: Newline  #608 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #608 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #608 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #608 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #608 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #608 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inputNL, outputNL,) = _coconut.data_field_getters(2)  #608 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #608 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inputNL', 'outputNL'))  #608 (line in Coconut source)

nativeNewline: Newline = CRLF() if _os.linesep == "\r\n" else LF()  #615 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #615 (line in Coconut source)
universalNewlineMode = NewlineMode(CRLF(), nativeNewline)  #616 (line in Coconut source)
nativeNewlineMode = NewlineMode(nativeNewline, nativeNewline)  #617 (line in Coconut source)
noNewlineTranslation = NewlineMode(LF(), LF())  #618 (line in Coconut source)


if TYPE_CHECKING:  #621 (line in Coconut source)
    def _python_newline(mode: NewlineMode, readable: bool, writable: bool) -> _coconut.typing.Optional[str]:  #621 (line in Coconut source)
        """Python's newline argument for a mode, for reading (if readable) and writing (if writable)."""  #621 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #621 (line in Coconut source)
else:  #621 (line in Coconut source)
    @_coconut_match_params('3 mode, readable, writable', {"mode": 'NewlineMode', "readable": 'bool', "writable": 'bool', "return": '_coconut.typing.Optional[str]'})  #621 (line in Coconut source)
    def _python_newline(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #621 (line in Coconut source)
        """Python's newline argument for a mode, for reading (if readable) and writing (if writable)."""  #621 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #621 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #621 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #621 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #621 (line in Coconut source)
        if TYPE_CHECKING:  #621 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #621 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #621 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #621 (line in Coconut source)
        if not _coconut_match_check_8:  #624 (line in Coconut source)
            if not TYPE_CHECKING:  #624 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut_match_args_len == 3)  #624 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[0], NewlineMode)):  #624 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #624 (line in Coconut source)
                if _coconut_match_args_len == 3:  #624 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #624 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, NewlineMode):  #624 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_38, NewlineMode, 'NewlineMode', 2)  #624 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #624 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_temp_39[0]  #624 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_39[1]  #624 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_40, LF)) and (_coconut.isinstance(_coconut_match_temp_41, LF)):  #624 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_match_temp_40, LF, 'LF', 0)  #624 (line in Coconut source)
                                _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_match_temp_41, LF, 'LF', 0)  #624 (line in Coconut source)
                                if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_43 is not None):  #624 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #624 (line in Coconut source)
                                        _coconut_match_check_8 = True  #624 (line in Coconut source)

            if _coconut_match_check_8:  #624 (line in Coconut source)

                    return "\n"  #624 (line in Coconut source)

        if not _coconut_match_check_8:  #625 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[0], NewlineMode)):  #625 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #625 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_sentinel  #625 (line in Coconut source)
                if TYPE_CHECKING:  #625 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #625 (line in Coconut source)
                    out = _coconut_sentinel  #625 (line in Coconut source)
                if _coconut_match_args_len == 3:  #625 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0]  #625 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_44, NewlineMode):  #625 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_match_temp_44, NewlineMode, 'NewlineMode', 2)  #625 (line in Coconut source)
                        if _coconut_match_temp_45 is not None:  #625 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_temp_45[0]  #625 (line in Coconut source)
                            _coconut_match_set_name_out = _coconut_match_temp_45[1]  #625 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_46, CRLF):  #625 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_match_temp_46, CRLF, 'CRLF', 0)  #625 (line in Coconut source)
                                if _coconut_match_temp_47 is not None:  #625 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #625 (line in Coconut source)
                                        _coconut_match_check_8 = True  #625 (line in Coconut source)
                if _coconut_match_check_8:  #625 (line in Coconut source)
                    if _coconut_match_set_name_out is not _coconut_sentinel:  #625 (line in Coconut source)
                        out = _coconut_match_set_name_out  #625 (line in Coconut source)
                if _coconut_match_check_8 and not (out == nativeNewline):  #625 (line in Coconut source)
                    _coconut_match_check_8 = False  #625 (line in Coconut source)

            if _coconut_match_check_8:  #625 (line in Coconut source)

                    if TYPE_CHECKING:  #625 (line in Coconut source)
                        assert out == nativeNewline  #625 (line in Coconut source)
                    return None  #625 (line in Coconut source)

        if not _coconut_match_check_8:  #626 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #626 (line in Coconut source)
            if TYPE_CHECKING:  #626 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #626 (line in Coconut source)
            if _coconut_match_args_len == 3:  #626 (line in Coconut source)
                if _coconut_match_args[2] is False:  #626 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0]  #626 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_48, NewlineMode):  #626 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_match_temp_48, NewlineMode, 'NewlineMode', 2)  #626 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #626 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_temp_49[0]  #626 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_50, LF):  #626 (line in Coconut source)
                                _coconut_match_temp_51 = _coconut_match_data_fields(_coconut_match_temp_50, LF, 'LF', 0)  #626 (line in Coconut source)
                                if _coconut_match_temp_51 is not None:  #626 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #626 (line in Coconut source)
                                        _coconut_match_check_8 = True  #626 (line in Coconut source)

            if _coconut_match_check_8:  #626 (line in Coconut source)

                    return "\n"  #626 (line in Coconut source)

        if not _coconut_match_check_8:  #627 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #627 (line in Coconut source)
            if TYPE_CHECKING:  #627 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #627 (line in Coconut source)
            if _coconut_match_args_len == 3:  #627 (line in Coconut source)
                if _coconut_match_args[2] is False:  #627 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #627 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, NewlineMode):  #627 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_52, NewlineMode, 'NewlineMode', 2)  #627 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #627 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_match_temp_53[0]  #627 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_54, CRLF):  #627 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut_match_data_fields(_coconut_match_temp_54, CRLF, 'CRLF', 0)  #627 (line in Coconut source)
                                if _coconut_match_temp_55 is not None:  #627 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #627 (line in Coconut source)
                                        _coconut_match_check_8 = True  #627 (line in Coconut source)

            if _coconut_match_check_8:  #627 (line in Coconut source)

                    return None  #627 (line in Coconut source)

        if not _coconut_match_check_8:  #628 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #628 (line in Coconut source)
            if TYPE_CHECKING:  #628 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #628 (line in Coconut source)
            if _coconut_match_args_len == 3:  #628 (line in Coconut source)
                if _coconut_match_args[1] is False:  #628 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #628 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, NewlineMode):  #628 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_data_fields(_coconut_match_temp_56, NewlineMode, 'NewlineMode', 2)  #628 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #628 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_match_temp_57[1]  #628 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_58, LF):  #628 (line in Coconut source)
                                _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_58, LF, 'LF', 0)  #628 (line in Coconut source)
                                if _coconut_match_temp_59 is not None:  #628 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #628 (line in Coconut source)
                                        _coconut_match_check_8 = True  #628 (line in Coconut source)

            if _coconut_match_check_8:  #628 (line in Coconut source)

                    return "\n"  #628 (line in Coconut source)

        if not _coconut_match_check_8:  #629 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #629 (line in Coconut source)
            if TYPE_CHECKING:  #629 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #629 (line in Coconut source)
            if _coconut_match_args_len == 3:  #629 (line in Coconut source)
                if _coconut_match_args[1] is False:  #629 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0]  #629 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, NewlineMode):  #629 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, NewlineMode, 'NewlineMode', 2)  #629 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #629 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_61[1]  #629 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_62, CRLF):  #629 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_62, CRLF, 'CRLF', 0)  #629 (line in Coconut source)
                                if _coconut_match_temp_63 is not None:  #629 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #629 (line in Coconut source)
                                        _coconut_match_check_8 = True  #629 (line in Coconut source)

            if _coconut_match_check_8:  #629 (line in Coconut source)

                    return "\r\n"  #629 (line in Coconut source)

        if not _coconut_match_check_8:  #630 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #630 (line in Coconut source)
            if TYPE_CHECKING:  #630 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #630 (line in Coconut source)
            if _coconut_match_args_len == 3:  #630 (line in Coconut source)
                if not _coconut_match_kwargs:  #630 (line in Coconut source)
                    _coconut_match_check_8 = True  #630 (line in Coconut source)

            if _coconut_match_check_8:  #630 (line in Coconut source)

                    raise _io_error(UnsupportedOperation(), "hSetNewlineMode", "a handle for both reading and writing has to translate both")  #631 (line in Coconut source)



        if _coconut_match_check_8 is False:  #621 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _python_newline:', _coconut_match_args)  #621 (line in Coconut source)




@_coconut_tco  #636 (line in Coconut source)
def _set_newline_mode(handle: T.Any, mode: NewlineMode) -> Unit:  #636 (line in Coconut source)
    file = _file(handle, "hSetNewlineMode")  #637 (line in Coconut source)
    return _coconut_tail_call_of(_reconfigure)(handle, "hSetNewlineMode", newline=_python_newline(mode, file.readable(), file.writable()))  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_newline_mode)  #636 (line in Coconut source)


@_coconut_tco  #641 (line in Coconut source)
def hSetNewlineMode(handle: T.Any, mode: NewlineMode) -> IO[Unit]:  #641 (line in Coconut source)
    """
    hSetNewlineMode :: Handle -> NewlineMode -> IO ()
    -- (reading CRLF newlines also accepts "\n" and "\r", as Python does)
    """  #645 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_newline_mode(handle, mode))  #646 (line in Coconut source)


# Temporary files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetNewlineMode)  #641 (line in Coconut source)


def _open_temp(directory: str, template: str, binary: bool, private: bool) -> (_coconut.typing.Tuple[str, T.Any]):  #652 (line in Coconut source)
    stem, ext = _os.path.splitext(template)  #653 (line in Coconut source)
    fd, path = _tempfile.mkstemp(ext, stem, directory)  #654 (line in Coconut source)
    if not private:  #655 (line in Coconut source)
        umask = _os.umask(0)  #656 (line in Coconut source)
        _os.umask(umask)  #657 (line in Coconut source)
        _os.chmod(path, 0o666 & ~umask)  #658 (line in Coconut source)
    return (path, _os.fdopen(fd, "w+b" if binary else "w+"))  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_temp)  #652 (line in Coconut source)


@_coconut_tco  #662 (line in Coconut source)
def openTempFile(directory: str, template: str) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #662 (line in Coconut source)
    """
    openTempFile :: FilePath -> String -> IO (FilePath, Handle)
    -- creates a file in dir with a new name like template's, readable only
    --  by its owner, and opens it for reading and writing; e.g.
    --  openTempFile("/tmp", "foo.ext") makes something like /tmp/fooXYZ.ext.
    --  Deleting it is up to you
    """  #669 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, False, True))  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openTempFile)  #662 (line in Coconut source)


@_coconut_tco  #673 (line in Coconut source)
def openBinaryTempFile(directory: str, template: str) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #673 (line in Coconut source)
    """
    openBinaryTempFile :: FilePath -> String -> IO (FilePath, Handle)
    """  #676 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, True, True))  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryTempFile)  #673 (line in Coconut source)


@_coconut_tco  #680 (line in Coconut source)
def openTempFileWithDefaultPermissions(directory: str, template: str) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #680 (line in Coconut source)
    """
    openTempFileWithDefaultPermissions :: FilePath -> String -> IO (FilePath, Handle)
    """  #683 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, False, False))  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openTempFileWithDefaultPermissions)  #680 (line in Coconut source)


@_coconut_tco  #687 (line in Coconut source)
def openBinaryTempFileWithDefaultPermissions(directory: str, template: str) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #687 (line in Coconut source)
    """
    openBinaryTempFileWithDefaultPermissions :: FilePath -> String -> IO (FilePath, Handle)
    """  #690 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, True, False))  #691 (line in Coconut source)


# Terminals:


#: the termios module, where there is one (not on Windows)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryTempFileWithDefaultPermissions)  #687 (line in Coconut source)


_termios: T.Any = safe_call(_importlib.import_module, "termios").result_or(None)  #698 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #698 (line in Coconut source)


@_coconut_tco  #701 (line in Coconut source)
def _termios_attrs(handle: T.Any) -> T.Any:  #701 (line in Coconut source)
    """The handle's terminal attributes, or None if it isn't a terminal (or termios is missing)."""  #702 (line in Coconut source)
    if _termios is not None and (hasattr)(handle, "isatty") and handle.isatty():  #703 (line in Coconut source)
        return _coconut_tail_call_of(_termios.tcgetattr)(handle.fileno())  #703 (line in Coconut source)
    return None  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_termios_attrs)  #701 (line in Coconut source)


def _get_echo(handle: T.Any) -> bool:  #708 (line in Coconut source)
    _coconut_where_attrs_0 = _termios_attrs(handle)  #710 (line in Coconut source)


    return _coconut_where_attrs_0 is None or bool(_coconut_where_attrs_0[3] & _termios.ECHO)  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_echo)  #708 (line in Coconut source)


@_coconut_tco  #709 (line in Coconut source)
def hGetEcho(handle: T.Any) -> IO[bool]:  #713 (line in Coconut source)
    """
    hGetEcho :: Handle -> IO Bool
    -- whether the terminal echoes input (True for handles that aren't terminals)
    """  #717 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_echo(handle))  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetEcho)  #713 (line in Coconut source)


def _set_echo(handle: T.Any, echo: bool) -> T.Tuple[()]:  #721 (line in Coconut source)
    attrs = _termios_attrs(handle)  #722 (line in Coconut source)
    if attrs is not None:  #723 (line in Coconut source)
        lflag = attrs[3] | _termios.ECHO if echo else attrs[3] & ~_termios.ECHO  #724 (line in Coconut source)
        _termios.tcsetattr(handle.fileno(), _termios.TCSANOW, attrs[:3] + [lflag,] + attrs[4:])  #725 (line in Coconut source)
    return ()  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_echo)  #721 (line in Coconut source)


@_coconut_tco  #729 (line in Coconut source)
def hSetEcho(handle: T.Any, echo: bool) -> IO[Unit]:  #729 (line in Coconut source)
    """
    hSetEcho :: Handle -> Bool -> IO ()
    -- turns terminal echo on or off (does nothing for handles that aren't
    --  terminals), as for reading a password
    """  #734 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_echo(handle, echo))  #735 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetEcho)  #729 (line in Coconut source)


__all__ = ["IO", "asIO", "unIO", "runIO", "fixIO", "putStr", "putChar", "putStrLn", "print", "getChar", "getLine", "getContents", "interact", "readIO", "readLn", "FilePath", "readFile", "readFile_", "writeFile", "appendFile", "IOError", "ioError", "userError", "Handle", "stdin", "stdout", "stderr", "IOMode", "ReadMode", "WriteMode", "AppendMode", "ReadWriteMode", "BufferMode", "NoBuffering", "LineBuffering", "BlockBuffering", "openFile", "openBinaryFile", "hClose", "withFile", "hGetLine", "hGetContents", "hGetContents_", "hGetChar", "hIsEOF", "isEOF", "hPutStr", "hPutStrLn", "hPutChar", "hPrint", "hFlush", "hSetBuffering", "hGetEcho", "hSetEcho", "getContents_", "withBinaryFile", "hLookAhead", "hWaitForInput", "hReady", "hGetBuffering", "SeekMode", "AbsoluteSeek", "RelativeSeek", "SeekFromEnd", "hTell", "hSeek", "HandlePosn", "hGetPosn", "hSetPosn", "hFileSize", "hSetFileSize", "hIsOpen", "hIsClosed", "hIsReadable", "hIsWritable", "hIsSeekable", "hIsTerminalDevice", "hShow", "TextEncoding", "latin1", "utf8", "utf8_bom", "utf16", "utf16le", "utf16be", "utf32", "utf32le", "utf32be", "char8", "localeEncoding", "mkTextEncoding", "hSetEncoding", "hGetEncoding", "hSetBinaryMode", "Newline", "LF", "CRLF", "NewlineMode", "nativeNewline", "universalNewlineMode", "nativeNewlineMode", "noNewlineTranslation", "hSetNewlineMode", "openTempFile", "openBinaryTempFile", "openTempFileWithDefaultPermissions", "openBinaryTempFileWithDefaultPermissions"]  #738 (line in Coconut source)
