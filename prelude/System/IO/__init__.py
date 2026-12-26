#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4a3abc3

# Compiled with Coconut version 3.4.0-post_dev75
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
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
from prelude.base.types import Unit  #62 (line in Coconut source)
from prelude.base.types import Maybe  #62 (line in Coconut source)
from prelude.base.types import Just  #62 (line in Coconut source)
from prelude.base.types import nothing  #62 (line in Coconut source)
from prelude.Control.Exception import bracket  #63 (line in Coconut source)


Handle = T.IO  #66 (line in Coconut source)


class _coconut_union_IOMode(_coconut.union_base):  #69 (line in Coconut source)
    """
    data IOMode = ReadMode | WriteMode | AppendMode | ReadWriteMode
    """  #72 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    if TYPE_CHECKING:  #69 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ReadMode], _coconut.typing.Type[WriteMode], _coconut.typing.Type[AppendMode], _coconut.typing.Type[ReadWriteMode]], ...]]'  #69 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IOMode]]'  #69 (line in Coconut source)
    else:  #69 (line in Coconut source)
        _coconut_union_variants = ('ReadMode', 'WriteMode', 'AppendMode', 'ReadWriteMode')  #69 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_IOMode = _coconut.class_named(_coconut_py_str('IOMode'))(_coconut_union_IOMode)  #69 (line in Coconut source)
class ReadMode(_coconut_union_IOMode, _coconut.collections.namedtuple("ReadMode", ()), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)

class WriteMode(_coconut_union_IOMode, _coconut.collections.namedtuple("WriteMode", ()), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ()  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)

class AppendMode(_coconut_union_IOMode, _coconut.collections.namedtuple("AppendMode", ()), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

class ReadWriteMode(_coconut_union_IOMode, _coconut.collections.namedtuple("ReadWriteMode", ()), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)



if TYPE_CHECKING:  #69 (line in Coconut source)
    IOMode = ReadMode | WriteMode | AppendMode | ReadWriteMode  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    _coconut_union_IOMode.__union_variants__ = (ReadMode, WriteMode, AppendMode, ReadWriteMode)  #69 (line in Coconut source)
    _coconut_union_IOMode.__union__ = _coconut_union_IOMode  #69 (line in Coconut source)
    IOMode = _coconut_union_IOMode  #69 (line in Coconut source)

class _coconut_union_BufferMode(_coconut.union_base):  #79 (line in Coconut source)
    """
    data BufferMode = NoBuffering | LineBuffering | BlockBuffering (Maybe Int)
    """  #82 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    if TYPE_CHECKING:  #79 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoBuffering], _coconut.typing.Type[LineBuffering], _coconut.typing.Type[BlockBuffering]], ...]]'  #79 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BufferMode]]'  #79 (line in Coconut source)
    else:  #79 (line in Coconut source)
        _coconut_union_variants = ('NoBuffering', 'LineBuffering', 'BlockBuffering')  #79 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_BufferMode = _coconut.class_named(_coconut_py_str('BufferMode'))(_coconut_union_BufferMode)  #79 (line in Coconut source)
class NoBuffering(_coconut_union_BufferMode, _coconut.collections.namedtuple("NoBuffering", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

class LineBuffering(_coconut_union_BufferMode, _coconut.collections.namedtuple("LineBuffering", ()), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ()  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)

class BlockBuffering(_coconut_union_BufferMode, _coconut.NamedTuple("BlockBuffering", [("size", 'Maybe[int]')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('size',)  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        size: Maybe[int]  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #85 (line in Coconut source)


if TYPE_CHECKING:  #79 (line in Coconut source)
    BufferMode = NoBuffering | LineBuffering | BlockBuffering  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    _coconut_union_BufferMode.__union_variants__ = (NoBuffering, LineBuffering, BlockBuffering)  #79 (line in Coconut source)
    _coconut_union_BufferMode.__union__ = _coconut_union_BufferMode  #79 (line in Coconut source)
    BufferMode = _coconut_union_BufferMode  #79 (line in Coconut source)

if TYPE_CHECKING:  #88 (line in Coconut source)
    def _python_mode(mode: IOMode) -> str:  #88 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #88 (line in Coconut source)
            if _coconut.isinstance(mode, ReadMode) or _coconut.isinstance(mode, WriteMode) or _coconut.isinstance(mode, AppendMode) or _coconut.isinstance(mode, ReadWriteMode):  #88 (line in Coconut source)
                pass  #88 (line in Coconut source)
            else:  #88 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #88 (line in Coconut source)
        if _coconut.isinstance(mode, ReadMode):  #90 (line in Coconut source)
            return "r"  #90 (line in Coconut source)
        if _coconut.isinstance(mode, WriteMode):  #91 (line in Coconut source)
            return "w"  #91 (line in Coconut source)
        if _coconut.isinstance(mode, AppendMode):  #92 (line in Coconut source)
            return "a"  #92 (line in Coconut source)
        if _coconut.isinstance(mode, ReadWriteMode):  #93 (line in Coconut source)
            return "r+"  #93 (line in Coconut source)


        # Opening and closing files:


        raise _coconut.NotImplementedError  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    @_coconut_match_params('1 mode', {"mode": 'IOMode', "return": 'str'})  #88 (line in Coconut source)
    def _python_mode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ReadMode):  #90 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is ReadMode and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, ReadMode, 'ReadMode', 0)  #90 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)

                return "r"  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, WriteMode):  #91 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is WriteMode and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, WriteMode, 'WriteMode', 0)  #91 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)

                return "w"  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, AppendMode):  #92 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is AppendMode and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, AppendMode, 'AppendMode', 0)  #92 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)

                return "a"  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ReadWriteMode):  #93 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ReadWriteMode and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, ReadWriteMode, 'ReadWriteMode', 0)  #93 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)

                return "r+"  #93 (line in Coconut source)






        if _coconut_match_check_0 is False:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _python_mode', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




@_coconut_tco  #99 (line in Coconut source)
def _open_creating(path: str, flags: int) -> int:  #99 (line in Coconut source)
    return _coconut_tail_call_of(_os.open)(  #99 (line in Coconut source)
        path, flags | _os.O_CREAT, 0o666)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_creating)  #99 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _open(path: str, mode: IOMode, kind: str="") -> T.Any:  #104 (line in Coconut source)
    """Opens a file, which any mode but ReadMode creates if there isn't one."""  #105 (line in Coconut source)
    return _coconut_tail_call_of(open)(  #106 (line in Coconut source)
        path,  #107 (line in Coconut source)
        _python_mode(mode) + kind,  #108 (line in Coconut source)
        opener=_open_creating if mode == ReadWriteMode() else None)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #104 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def openFile(path: str, mode: IOMode) -> IO[T.Any]:  #113 (line in Coconut source)
    """
    openFile :: FilePath -> IOMode -> IO Handle
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open(path, mode))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openFile)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def openBinaryFile(path: str, mode: IOMode) -> IO[T.Any]:  #120 (line in Coconut source)
    """
    openBinaryFile :: FilePath -> IOMode -> IO Handle
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open(path, mode, "b"))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryFile)  #120 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def withBinaryFile(path: str, mode: IOMode, func: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_R_0]]) -> IO[_coconut_typevar_R_0]:  #127 (line in Coconut source)
    """
    withBinaryFile :: FilePath -> IOMode -> (Handle -> IO r) -> IO r
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(openBinaryFile(path, mode), hClose, func)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBinaryFile)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def hClose(handle: T.Any) -> IO[Unit]:  #134 (line in Coconut source)
    """
    hClose :: Handle -> IO ()
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: handle.close() or ())  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClose)  #134 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def withFile(path: str, mode: IOMode, func: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_R_1]]) -> IO[_coconut_typevar_R_1]:  #141 (line in Coconut source)
    """
    withFile :: FilePath -> IOMode -> (Handle -> IO r) -> IO r
    -- the handle is closed when func's action finishes (or raises)
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(openFile(path, mode), hClose, func)  #146 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFile)  #141 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _io_error(  #152 (line in Coconut source)
    t: IOErrorType,  #153 (line in Coconut source)
    location: str,  #154 (line in Coconut source)
    description: str,  #155 (line in Coconut source)
    handle: T.Any=None  #156 (line in Coconut source)
    ) -> OSError:  #157 (line in Coconut source)
    return _coconut_tail_call_of(_make)(t, location, description, handle, None)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_io_error)  #152 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def hGetLine(handle: T.Any) -> IO[str]:  #161 (line in Coconut source)
    """
    hGetLine :: Handle -> IO String
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_line(handle, "hGetLine"))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetLine)  #161 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def hGetContents(handle: T.Any) -> IO[str]:  #168 (line in Coconut source)
    """
    hGetContents :: Handle -> IO String
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_all(handle, "hGetContents"))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetContents)  #168 (line in Coconut source)


hGetContents_ = hGetContents  #175 (line in Coconut source)
getContents_ = getContents  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def hGetChar(handle: T.Any) -> IO[str]:  #179 (line in Coconut source)
    """
    hGetChar :: Handle -> IO Char
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_char(handle, "hGetChar"))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetChar)  #179 (line in Coconut source)


if TYPE_CHECKING:  #186 (line in Coconut source)
    def _peek_char(file: T.Any) -> T.Any:  #186 (line in Coconut source)
        """The next character (or byte) of file, or "" at its end, leaving it to be read."""  #186 (line in Coconut source)

        _coconut_case_file_0 = file  #189 (line in Coconut source)
        if _coconut_case_file_0.seekable():  #189 (line in Coconut source)
            pos = _coconut_case_file_0.tell()  #190 (line in Coconut source)
            _coconut_case_c_0 = _coconut_case_file_0.read(1)  #191 (line in Coconut source)
            _coconut_case_file_0.seek(pos)  #192 (line in Coconut source)
            return _coconut_case_c_0  #193 (line in Coconut source)
        _coconut_case_file_1 = file  #194 (line in Coconut source)
        if _ahead.get(_coconut_case_file_1):  #194 (line in Coconut source)
            return _ahead[_coconut_case_file_1]  #194 (line in Coconut source)
        _coconut_case_file_2 = _coconut_sentinel  #195 (line in Coconut source)
        if (hasattr)(_coconut_case_file_2, "peek"):  #195 (line in Coconut source)
            return (bytes)(_coconut_iter_getitem(_coconut_case_file_2.peek(1), _coconut.slice(None, 1)))  #195 (line in Coconut source)
        # (as long as no text has been decoded from the pipe, its bytes can stay in its buffer)
        _coconut_case_file_3 = _coconut_sentinel  #197 (line in Coconut source)
        if _coconut_case_file_3 not in _ahead and not _coconut_case_file_3.buffer.peek(1):  #197 (line in Coconut source)
            return ""  #197 (line in Coconut source)
        _coconut_case_file_4 = _coconut_sentinel  #198 (line in Coconut source)
        _coconut_case_c_1 = _coconut_case_file_4.read(1)  #199 (line in Coconut source)
        _ahead[_coconut_case_file_4] = _coconut_case_c_1  # NOQA (the lookahead of a file is part of its position)  #200 (line in Coconut source)
        return _coconut_case_c_1  #201 (line in Coconut source)


else:  #186 (line in Coconut source)
    @_coconut_match_params('0 file', {"file": 'T.Any', "return": 'T.Any'})  #186 (line in Coconut source)
    def _peek_char(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)
        """The next character (or byte) of file, or "" at its end, leaving it to be read."""  #186 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #186 (line in Coconut source)
        if not _coconut_match_check_1:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #189 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_8  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_1 = True  #189 (line in Coconut source)
            if _coconut_match_check_1:  #189 (line in Coconut source)
                file = _coconut_match_set_name_file  #189 (line in Coconut source)
                if file.seekable():  #189 (line in Coconut source)

                    pos = file.tell()  #190 (line in Coconut source)
                    c = file.read(1)  #191 (line in Coconut source)
                    file.seek(pos)  #192 (line in Coconut source)
                    return c  #193 (line in Coconut source)
                else:  #189 (line in Coconut source)
                    _coconut_match_check_1 = False  #189 (line in Coconut source)

        if not _coconut_match_check_1:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #194 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_9  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_1 = True  #194 (line in Coconut source)
            if _coconut_match_check_1:  #194 (line in Coconut source)
                file = _coconut_match_set_name_file  #194 (line in Coconut source)
                if _ahead.get(file):  #194 (line in Coconut source)

                    return _ahead[file]  #194 (line in Coconut source)
                else:  #194 (line in Coconut source)
                    _coconut_match_check_1 = False  #194 (line in Coconut source)

        if not _coconut_match_check_1:  #195 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #195 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #195 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_10  #195 (line in Coconut source)
                if not _coconut_match_kwargs:  #195 (line in Coconut source)
                    _coconut_match_check_1 = True  #195 (line in Coconut source)
            if _coconut_match_check_1:  #195 (line in Coconut source)
                file = _coconut_match_set_name_file  #195 (line in Coconut source)
                if (hasattr)(file, "peek"):  #195 (line in Coconut source)

                    return (bytes)(_coconut_iter_getitem(file.peek(1), _coconut.slice(None, 1)))  #195 (line in Coconut source)

                else:  #195 (line in Coconut source)
                    _coconut_match_check_1 = False  #195 (line in Coconut source)

        if not _coconut_match_check_1:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #197 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_11  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_1 = True  #197 (line in Coconut source)
            if _coconut_match_check_1:  #197 (line in Coconut source)
                file = _coconut_match_set_name_file  #197 (line in Coconut source)
                if file not in _ahead and not file.buffer.peek(1):  #197 (line in Coconut source)

                    return ""  #197 (line in Coconut source)
                else:  #197 (line in Coconut source)
                    _coconut_match_check_1 = False  #197 (line in Coconut source)

        if not _coconut_match_check_1:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #198 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_12  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_1 = True  #198 (line in Coconut source)
            if _coconut_match_check_1:  #198 (line in Coconut source)
                file = _coconut_match_set_name_file  #198 (line in Coconut source)

                c = file.read(1)  #199 (line in Coconut source)
                _ahead[file] = c  # NOQA (the lookahead of a file is part of its position)  #200 (line in Coconut source)
                return c  #201 (line in Coconut source)



        if _coconut_match_check_1 is False:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _peek_char', _coconut_match_args, _coconut_match_kwargs)  #186 (line in Coconut source)




if TYPE_CHECKING:  #204 (line in Coconut source)
    def _is_eof(file: T.Any) -> bool:  #204 (line in Coconut source)

        _coconut_case_file_5 = file  #206 (line in Coconut source)
        if not _coconut_case_file_5.seekable() and (hasattr)(_coconut_case_file_5, "buffer") and _coconut_case_file_5 not in _ahead:  #207 (line in Coconut source)
            return not _coconut_case_file_5.buffer.peek(1)  #208 (line in Coconut source)
        _coconut_case_file_6 = _coconut_sentinel  #209 (line in Coconut source)
        return not _peek_char(_coconut_case_file_6)  #209 (line in Coconut source)


else:  #204 (line in Coconut source)
    @_coconut_match_params('0 file', {"file": 'T.Any', "return": 'bool'})  #204 (line in Coconut source)
    def _is_eof(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #204 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #204 (line in Coconut source)
        if not _coconut_match_check_2:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #206 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_13  #206 (line in Coconut source)
                if not _coconut_match_kwargs:  #206 (line in Coconut source)
                    _coconut_match_check_2 = True  #206 (line in Coconut source)
            if _coconut_match_check_2:  #206 (line in Coconut source)
                file = _coconut_match_set_name_file  #206 (line in Coconut source)
                if not file.seekable() and (hasattr)(file, "buffer") and file not in _ahead:  #207 (line in Coconut source)

                    return not file.buffer.peek(1)  #208 (line in Coconut source)
                else:  #207 (line in Coconut source)
                    _coconut_match_check_2 = False  #206 (line in Coconut source)

        if not _coconut_match_check_2:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #209 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_14  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_2 = True  #209 (line in Coconut source)
            if _coconut_match_check_2:  #209 (line in Coconut source)
                file = _coconut_match_set_name_file  #209 (line in Coconut source)

                return not _peek_char(file)  #209 (line in Coconut source)



        if _coconut_match_check_2 is False:  #204 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_eof', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)




@_coconut_tco  #212 (line in Coconut source)
def hIsEOF(handle: T.Any) -> IO[bool]:  #212 (line in Coconut source)
    """
    hIsEOF :: Handle -> IO Bool
    -- waits for input if there is none yet, as in Haskell
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _is_eof(_file(handle, "hIsEOF")))  #217 (line in Coconut source)


#: isEOF :: IO Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsEOF)  #212 (line in Coconut source)


isEOF: IO[bool] = hIsEOF(stdin)  #221 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #221 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def hLookAhead(handle: T.Any) -> IO[str]:  #224 (line in Coconut source)
    """
    hLookAhead :: Handle -> IO Char
    -- the next character, without reading it
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _peek_char(_file(handle, "hLookAhead")) or _throw_eof("hLookAhead", handle))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hLookAhead)  #224 (line in Coconut source)


def _probe(file: T.Any) -> bool:  #232 (line in Coconut source)
    """Whether a pipe has input that's already been read into its buffers, which select can't see."""  #233 (line in Coconut source)
    _os.set_blocking(file.fileno(), False)  #234 (line in Coconut source)
    try:  #235 (line in Coconut source)
        return bool(_peek_char(file))  #236 (line in Coconut source)
    finally:  #237 (line in Coconut source)
        _os.set_blocking(file.fileno(), True)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_probe)  #232 (line in Coconut source)


def _selects(file: T.Any, timeout: _coconut.typing.Optional[float]) -> bool:  #241 (line in Coconut source)
    return bool(  #241 (line in Coconut source)
        _select.select([file.fileno(),], [], [], timeout)[0])  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_selects)  #241 (line in Coconut source)


def _wait_for_input(handle: T.Any, timeout: _coconut.typing.Optional[float]) -> bool:  #246 (line in Coconut source)
    file = _file(handle, "hWaitForInput")  #247 (line in Coconut source)
    if (  #248 (line in Coconut source)
        not file.seekable()  #249 (line in Coconut source)
        and not _ahead.get(file)  #250 (line in Coconut source)
        and not _selects(file, 0)  #251 (line in Coconut source)
        and not _probe(file)  #252 (line in Coconut source)
        and not _selects(file, timeout)):  #253 (line in Coconut source)
        return False  #255 (line in Coconut source)
    if _is_eof(file):  #256 (line in Coconut source)
        _throw_eof("hWaitForInput", handle)  #257 (line in Coconut source)
    return True  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_input)  #246 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def hWaitForInput(handle: T.Any, millis: int) -> IO[bool]:  #261 (line in Coconut source)
    """
    hWaitForInput :: Handle -> Int -> IO Bool
    -- waits up to millis milliseconds (or forever, if it's negative) for
    --  input, and returns whether there is any; raises an EOF error at the
    --  end of the input
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _wait_for_input(handle, None if millis < 0 else millis / 1000))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hWaitForInput)  #261 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def hReady(handle: T.Any) -> IO[bool]:  #271 (line in Coconut source)
    """
    hReady :: Handle -> IO Bool
    -- whether there's input that can be read without waiting
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(hWaitForInput)(handle, 0)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hReady)  #271 (line in Coconut source)


readFile_ = readFile  #279 (line in Coconut source)


# Writing:


@_coconut_tco  #285 (line in Coconut source)
def hPutStr(handle: T.Any, s: str) -> IO[Unit]:  #285 (line in Coconut source)
    """
    hPutStr :: Handle -> String -> IO ()
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(handle, s, "hPutStr"))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStr)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def hPutStrLn(handle: T.Any, s: str) -> IO[Unit]:  #292 (line in Coconut source)
    """
    hPutStrLn :: Handle -> String -> IO ()
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(handle, s + "\n")  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStrLn)  #292 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def hPutChar(handle: T.Any, c: str) -> IO[Unit]:  #299 (line in Coconut source)
    """
    hPutChar :: Handle -> Char -> IO ()
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(handle, c)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutChar)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def hPrint(handle: T.Any, x: T.Any) -> IO[Unit]:  #306 (line in Coconut source)
    """
    hPrint :: Show a => Handle -> a -> IO ()
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(hPutStrLn)(handle, show(x))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPrint)  #306 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def hFlush(handle: T.Any) -> IO[Unit]:  #313 (line in Coconut source)
    """
    hFlush :: Handle -> IO ()
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hFlush").flush() or ())  #317 (line in Coconut source)


# Buffering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hFlush)  #313 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def hSetBuffering(handle: T.Any, mode: BufferMode) -> IO[Unit]:  #323 (line in Coconut source)
    """
    hSetBuffering :: Handle -> BufferMode -> IO ()
    -- changes when what's written to a text handle reaches the file: at
    --  once, at the end of each line, or when the buffer fills up (Python
    --  chooses its size). Binary handles keep the buffering they have
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_buffering(_file(handle, "hSetBuffering"), mode))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetBuffering)  #323 (line in Coconut source)


def _set_buffering(file: T.Any, mode: BufferMode) -> Unit:  #333 (line in Coconut source)
    if (hasattr)(file, "reconfigure"):  #334 (line in Coconut source)
        file.reconfigure(  #335 (line in Coconut source)
            line_buffering=(isinstance)(mode, LineBuffering),  #336 (line in Coconut source)
            write_through=(isinstance)(mode, NoBuffering))  #337 (line in Coconut source)
    file.flush()  #339 (line in Coconut source)
    return ()  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_buffering)  #333 (line in Coconut source)


if TYPE_CHECKING:  #343 (line in Coconut source)
    def _get_buffering(file: T.Any) -> BufferMode:  #343 (line in Coconut source)

        _coconut_case_file_7 = file  #345 (line in Coconut source)
        if getattr(_coconut_case_file_7, "write_through", False):  #345 (line in Coconut source)
            return NoBuffering()  #345 (line in Coconut source)
        _coconut_case_file_8 = _coconut_sentinel  #346 (line in Coconut source)
        if getattr(_coconut_case_file_8, "line_buffering", False):  #346 (line in Coconut source)
            return LineBuffering()  #346 (line in Coconut source)
        return BlockBuffering(nothing)  #347 (line in Coconut source)


else:  #343 (line in Coconut source)
    @_coconut_match_params('0 file', {"file": 'T.Any', "return": 'BufferMode'})  #343 (line in Coconut source)
    def _get_buffering(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #343 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #343 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #343 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #343 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #343 (line in Coconut source)
        if not _coconut_match_check_3:  #345 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #345 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #345 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_15  #345 (line in Coconut source)
                if not _coconut_match_kwargs:  #345 (line in Coconut source)
                    _coconut_match_check_3 = True  #345 (line in Coconut source)
            if _coconut_match_check_3:  #345 (line in Coconut source)
                file = _coconut_match_set_name_file  #345 (line in Coconut source)
                if getattr(file, "write_through", False):  #345 (line in Coconut source)

                    return NoBuffering()  #345 (line in Coconut source)
                else:  #345 (line in Coconut source)
                    _coconut_match_check_3 = False  #345 (line in Coconut source)

        if not _coconut_match_check_3:  #346 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #346 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #346 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_16  #346 (line in Coconut source)
                if not _coconut_match_kwargs:  #346 (line in Coconut source)
                    _coconut_match_check_3 = True  #346 (line in Coconut source)
            if _coconut_match_check_3:  #346 (line in Coconut source)
                file = _coconut_match_set_name_file  #346 (line in Coconut source)
                if getattr(file, "line_buffering", False):  #346 (line in Coconut source)

                    return LineBuffering()  #346 (line in Coconut source)
                else:  #346 (line in Coconut source)
                    _coconut_match_check_3 = False  #346 (line in Coconut source)

        if not _coconut_match_check_3:  #347 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #347 (line in Coconut source)
            if _coconut_match_args_len == 1:  #347 (line in Coconut source)
                if not _coconut_match_kwargs:  #347 (line in Coconut source)
                    _coconut_match_check_3 = True  #347 (line in Coconut source)
            if _coconut_match_check_3:  #347 (line in Coconut source)

                return BlockBuffering(nothing)  #347 (line in Coconut source)



        if _coconut_match_check_3 is False:  #343 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_buffering', _coconut_match_args, _coconut_match_kwargs)  #343 (line in Coconut source)




@_coconut_tco  #350 (line in Coconut source)
def hGetBuffering(handle: T.Any) -> IO[BufferMode]:  #350 (line in Coconut source)
    """
    hGetBuffering :: Handle -> IO BufferMode
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_buffering(_file(handle, "hGetBuffering")))  #354 (line in Coconut source)


# Seeking and file sizes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetBuffering)  #350 (line in Coconut source)


class _coconut_union_SeekMode(_coconut.union_base):  #360 (line in Coconut source)
    """
    data SeekMode = AbsoluteSeek | RelativeSeek | SeekFromEnd
    """  #363 (line in Coconut source)
    __slots__ = ()  #360 (line in Coconut source)
    if TYPE_CHECKING:  #360 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AbsoluteSeek], _coconut.typing.Type[RelativeSeek], _coconut.typing.Type[SeekFromEnd]], ...]]'  #360 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SeekMode]]'  #360 (line in Coconut source)
    else:  #360 (line in Coconut source)
        _coconut_union_variants = ('AbsoluteSeek', 'RelativeSeek', 'SeekFromEnd')  #360 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SeekMode = _coconut.class_named(_coconut_py_str('SeekMode'))(_coconut_union_SeekMode)  #360 (line in Coconut source)
class AbsoluteSeek(_coconut_union_SeekMode, _coconut.collections.namedtuple("AbsoluteSeek", ()), _coconut.union_variant):  #364 (line in Coconut source)
    __slots__ = ()  #364 (line in Coconut source)
    _coconut_is_data = True  #364 (line in Coconut source)
    __match_args__ = ()  #364 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #364 (line in Coconut source)
    def __eq__(self, other):  #364 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #364 (line in Coconut source)
    def __hash__(self):  #364 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #364 (line in Coconut source)
    if not TYPE_CHECKING:  #364 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #364 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #364 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #364 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #364 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #364 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #364 (line in Coconut source)

class RelativeSeek(_coconut_union_SeekMode, _coconut.collections.namedtuple("RelativeSeek", ()), _coconut.union_variant):  #365 (line in Coconut source)
    __slots__ = ()  #365 (line in Coconut source)
    _coconut_is_data = True  #365 (line in Coconut source)
    __match_args__ = ()  #365 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #365 (line in Coconut source)
    def __eq__(self, other):  #365 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #365 (line in Coconut source)
    def __hash__(self):  #365 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #365 (line in Coconut source)
    if not TYPE_CHECKING:  #365 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #365 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #365 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #365 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #365 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #365 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #365 (line in Coconut source)

class SeekFromEnd(_coconut_union_SeekMode, _coconut.collections.namedtuple("SeekFromEnd", ()), _coconut.union_variant):  #366 (line in Coconut source)
    __slots__ = ()  #366 (line in Coconut source)
    _coconut_is_data = True  #366 (line in Coconut source)
    __match_args__ = ()  #366 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #366 (line in Coconut source)
    def __eq__(self, other):  #366 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #366 (line in Coconut source)
    def __hash__(self):  #366 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #366 (line in Coconut source)
    if not TYPE_CHECKING:  #366 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #366 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #366 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #366 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #366 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #366 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #366 (line in Coconut source)



if TYPE_CHECKING:  #360 (line in Coconut source)
    SeekMode = AbsoluteSeek | RelativeSeek | SeekFromEnd  #360 (line in Coconut source)
else:  #360 (line in Coconut source)
    _coconut_union_SeekMode.__union_variants__ = (AbsoluteSeek, RelativeSeek, SeekFromEnd)  #360 (line in Coconut source)
    _coconut_union_SeekMode.__union__ = _coconut_union_SeekMode  #360 (line in Coconut source)
    SeekMode = _coconut_union_SeekMode  #360 (line in Coconut source)

@_coconut_tco  #369 (line in Coconut source)
def hTell(handle: T.Any) -> IO[int]:  #369 (line in Coconut source)
    """
    hTell :: Handle -> IO Integer
    -- the position in the file, in bytes for a binary handle; for a text
    --  handle, what it's for is to be given back to hSeek
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hTell").tell())  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hTell)  #369 (line in Coconut source)


def _end_of(file: T.Any) -> int:  #378 (line in Coconut source)
    """The position of the end of file, leaving file where it was."""  #379 (line in Coconut source)
    pos = file.tell()  #380 (line in Coconut source)
    end = file.seek(0, _os.SEEK_END)  #381 (line in Coconut source)
    file.seek(pos)  #382 (line in Coconut source)
    return end  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end_of)  #378 (line in Coconut source)


if TYPE_CHECKING:  #386 (line in Coconut source)
    def _seek_target(file: T.Any, mode: SeekMode, offset: int) -> int:  #386 (line in Coconut source)
        """The absolute position to seek to (Python only seeks relatively in binary files)."""  #386 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #386 (line in Coconut source)
            if _coconut.isinstance(mode, AbsoluteSeek) or _coconut.isinstance(mode, RelativeSeek) or _coconut.isinstance(mode, SeekFromEnd):  #386 (line in Coconut source)
                pass  #386 (line in Coconut source)
            else:  #386 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #386 (line in Coconut source)
        if _coconut.isinstance(mode, AbsoluteSeek):  #389 (line in Coconut source)
            return offset  #389 (line in Coconut source)
        if _coconut.isinstance(mode, RelativeSeek):  #390 (line in Coconut source)
            return file.tell() + offset  #390 (line in Coconut source)
        if _coconut.isinstance(mode, SeekFromEnd):  #391 (line in Coconut source)
            return _end_of(file) + offset  #391 (line in Coconut source)


        raise _coconut.NotImplementedError  #386 (line in Coconut source)
else:  #386 (line in Coconut source)
    @_coconut_match_params('2 file, mode, offset', {"file": 'T.Any', "mode": 'SeekMode', "offset": 'int', "return": 'int'})  #386 (line in Coconut source)
    def _seek_target(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #386 (line in Coconut source)
        """The absolute position to seek to (Python only seeks relatively in binary files)."""  #386 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #386 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #386 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #386 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #386 (line in Coconut source)
        if not _coconut_match_check_4:  #389 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #389 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("offset" in _coconut_match_kwargs)):  #389 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #389 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("offset")  #389 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, AbsoluteSeek):  #389 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is AbsoluteSeek and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, AbsoluteSeek, 'AbsoluteSeek', 0)  #389 (line in Coconut source)
                    _coconut_match_set_name_offset = _coconut_match_temp_18  #389 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #389 (line in Coconut source)
                        if not _coconut_match_kwargs:  #389 (line in Coconut source)
                            _coconut_match_check_4 = True  #389 (line in Coconut source)
            if _coconut_match_check_4:  #389 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #389 (line in Coconut source)

                return offset  #389 (line in Coconut source)

        if not _coconut_match_check_4:  #390 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #390 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("file" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("offset" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_args[0]  #390 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #390 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("offset")  #390 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, RelativeSeek):  #390 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is RelativeSeek and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, RelativeSeek, 'RelativeSeek', 0)  #390 (line in Coconut source)
                    _coconut_match_set_name_offset = _coconut_match_temp_21  #390 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #390 (line in Coconut source)
                        if not _coconut_match_kwargs:  #390 (line in Coconut source)
                            _coconut_match_check_4 = True  #390 (line in Coconut source)
            if _coconut_match_check_4:  #390 (line in Coconut source)
                file = _coconut_match_set_name_file  #390 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #390 (line in Coconut source)

                return file.tell() + offset  #390 (line in Coconut source)

        if not _coconut_match_check_4:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #391 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("file" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("offset" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_args[0]  #391 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #391 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("offset")  #391 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, SeekFromEnd):  #391 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is SeekFromEnd and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, SeekFromEnd, 'SeekFromEnd', 0)  #391 (line in Coconut source)
                    _coconut_match_set_name_offset = _coconut_match_temp_24  #391 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #391 (line in Coconut source)
                        if not _coconut_match_kwargs:  #391 (line in Coconut source)
                            _coconut_match_check_4 = True  #391 (line in Coconut source)
            if _coconut_match_check_4:  #391 (line in Coconut source)
                file = _coconut_match_set_name_file  #391 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #391 (line in Coconut source)

                return _end_of(file) + offset  #391 (line in Coconut source)



        if _coconut_match_check_4 is False:  #386 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _seek_target', _coconut_match_args, _coconut_match_kwargs)  #386 (line in Coconut source)




def _seek(handle: T.Any, mode: SeekMode, offset: int) -> Unit:  #394 (line in Coconut source)
    file = _file(handle, "hSeek")  #395 (line in Coconut source)
    target = _seek_target(file, mode, offset)  #396 (line in Coconut source)
    if target < 0:  #397 (line in Coconut source)
        raise _io_error(InvalidArgument(), "hSeek", "negative position", handle)  #398 (line in Coconut source)
    file.seek(target)  #399 (line in Coconut source)
    return ()  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seek)  #394 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def hSeek(handle: T.Any, mode: SeekMode, offset: int) -> IO[Unit]:  #403 (line in Coconut source)
    """
    hSeek :: Handle -> SeekMode -> Integer -> IO ()
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _seek(handle, mode, offset))  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSeek)  #403 (line in Coconut source)


class HandlePosn(_coconut.NamedTuple("HandlePosn", [("handle", 'T.Any'), ("position", 'int')])):  #410 (line in Coconut source)
    """
    data HandlePosn
    -- a position in a file, from hGetPosn, that hSetPosn returns to
    """  #414 (line in Coconut source)
    __slots__ = ()  #410 (line in Coconut source)
    _coconut_is_data = True  #410 (line in Coconut source)
    __match_args__ = ('handle', 'position')  #410 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #410 (line in Coconut source)
    def __eq__(self, other):  #410 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #410 (line in Coconut source)
    def __hash__(self):  #410 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #410 (line in Coconut source)
    if not TYPE_CHECKING:  #410 (line in Coconut source)
        handle: T.Any  #410 (line in Coconut source)
        position: int  #410 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #410 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #410 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #410 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #410 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #410 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handle, position,) = _coconut.data_field_getters(2)  #410 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #410 (line in Coconut source)

    def __show__(self) -> str:  #415 (line in Coconut source)
        return f"{self.handle!r} at position {self.position}"  #415 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handle', 'position'))  #415 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def hGetPosn(handle: T.Any) -> IO[HandlePosn]:  #418 (line in Coconut source)
    """
    hGetPosn :: Handle -> IO HandlePosn
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: HandlePosn(handle, _file(handle, "hGetPosn").tell()))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetPosn)  #418 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def hSetPosn(posn: HandlePosn) -> IO[Unit]:  #425 (line in Coconut source)
    """
    hSetPosn :: HandlePosn -> IO ()
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(hSeek)(posn.handle, AbsoluteSeek(), posn.position)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetPosn)  #425 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def _file_size(file: T.Any) -> int:  #432 (line in Coconut source)
    file.flush()  #433 (line in Coconut source)
    return _coconut_tail_call_of(_end_of)(file)  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_size)  #432 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def hFileSize(handle: T.Any) -> IO[int]:  #437 (line in Coconut source)
    """
    hFileSize :: Handle -> IO Integer
    -- in bytes
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file_size(_file(handle, "hFileSize")))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hFileSize)  #437 (line in Coconut source)


def _set_file_size(file: T.Any, size: int) -> Unit:  #445 (line in Coconut source)
    file.flush()  #446 (line in Coconut source)
    file.truncate(size)  #447 (line in Coconut source)
    return ()  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_file_size)  #445 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def hSetFileSize(handle: T.Any, size: int) -> IO[Unit]:  #451 (line in Coconut source)
    """
    hSetFileSize :: Handle -> Integer -> IO ()
    -- truncates the file, or extends it with zero bytes
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_file_size(_file(handle, "hSetFileSize"), size))  #456 (line in Coconut source)


# Properties of handles:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetFileSize)  #451 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def _closed(handle: T.Any) -> bool:  #462 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(handle, "closed", False)  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #462 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def hIsOpen(handle: T.Any) -> IO[bool]:  #465 (line in Coconut source)
    """
    hIsOpen :: Handle -> IO Bool
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: not _closed(handle))  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsOpen)  #465 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def hIsClosed(handle: T.Any) -> IO[bool]:  #472 (line in Coconut source)
    """
    hIsClosed :: Handle -> IO Bool
    """  #475 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _closed(handle))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsClosed)  #472 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def hIsReadable(handle: T.Any) -> IO[bool]:  #479 (line in Coconut source)
    """
    hIsReadable :: Handle -> IO Bool
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsReadable").readable())  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsReadable)  #479 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def hIsWritable(handle: T.Any) -> IO[bool]:  #486 (line in Coconut source)
    """
    hIsWritable :: Handle -> IO Bool
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsWritable").writable())  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsWritable)  #486 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def hIsSeekable(handle: T.Any) -> IO[bool]:  #493 (line in Coconut source)
    """
    hIsSeekable :: Handle -> IO Bool
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsSeekable").seekable())  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsSeekable)  #493 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def hIsTerminalDevice(handle: T.Any) -> IO[bool]:  #500 (line in Coconut source)
    """
    hIsTerminalDevice :: Handle -> IO Bool
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsTerminalDevice").isatty())  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsTerminalDevice)  #500 (line in Coconut source)


if TYPE_CHECKING:  #507 (line in Coconut source)
    def _show_buffering(mode: BufferMode) -> str:  #507 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #507 (line in Coconut source)
            if _coconut.isinstance(mode, NoBuffering) or _coconut.isinstance(mode, LineBuffering) or _coconut.isinstance(mode, BlockBuffering):  #507 (line in Coconut source)
                pass  #507 (line in Coconut source)
            else:  #507 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #507 (line in Coconut source)
        if _coconut.isinstance(mode, NoBuffering):  #509 (line in Coconut source)
            return "none"  #509 (line in Coconut source)
        if _coconut.isinstance(mode, LineBuffering):  #510 (line in Coconut source)
            return "line"  #510 (line in Coconut source)
        if _coconut.isinstance(mode, BlockBuffering):  #511 (line in Coconut source)
            return "block (default)"  #511 (line in Coconut source)


        raise _coconut.NotImplementedError  #507 (line in Coconut source)
else:  #507 (line in Coconut source)
    @_coconut_match_params('1 mode', {"mode": 'BufferMode', "return": 'str'})  #507 (line in Coconut source)
    def _show_buffering(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #507 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #507 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #507 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #507 (line in Coconut source)
        if not _coconut_match_check_5:  #509 (line in Coconut source)
            if _coconut_match_args_len == 1:  #509 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #509 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, NoBuffering):  #509 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is NoBuffering and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, NoBuffering, 'NoBuffering', 0)  #509 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #509 (line in Coconut source)
                        if not _coconut_match_kwargs:  #509 (line in Coconut source)
                            _coconut_match_check_5 = True  #509 (line in Coconut source)
            if _coconut_match_check_5:  #509 (line in Coconut source)

                return "none"  #509 (line in Coconut source)

        if not _coconut_match_check_5:  #510 (line in Coconut source)
            if _coconut_match_args_len == 1:  #510 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #510 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, LineBuffering):  #510 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is LineBuffering and _coconut.len(_coconut_match_temp_28) == 0 else _coconut_match_data_fields(_coconut_match_temp_28, LineBuffering, 'LineBuffering', 0)  #510 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #510 (line in Coconut source)
                        if not _coconut_match_kwargs:  #510 (line in Coconut source)
                            _coconut_match_check_5 = True  #510 (line in Coconut source)
            if _coconut_match_check_5:  #510 (line in Coconut source)

                return "line"  #510 (line in Coconut source)

        if not _coconut_match_check_5:  #511 (line in Coconut source)
            if _coconut_match_args_len == 1:  #511 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #511 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, BlockBuffering):  #511 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is BlockBuffering and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, BlockBuffering, 'BlockBuffering', 1)  #511 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #511 (line in Coconut source)
                        if not _coconut_match_kwargs:  #511 (line in Coconut source)
                            _coconut_match_check_5 = True  #511 (line in Coconut source)
            if _coconut_match_check_5:  #511 (line in Coconut source)

                return "block (default)"  #511 (line in Coconut source)



        if _coconut_match_check_5 is False:  #507 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_buffering', _coconut_match_args, _coconut_match_kwargs)  #507 (line in Coconut source)




if TYPE_CHECKING:  #514 (line in Coconut source)
    def _show_handle(handle: T.Any) -> str:  #514 (line in Coconut source)

        _coconut_case_item_0 = handle  #516 (line in Coconut source)
        if _coconut.bool():  #516 (line in Coconut source)
            _coconut_case_handle_0 = _coconut_sentinel  #516 (line in Coconut source)
            return f"{{loc={_location(_coconut_case_handle_0)},type=closed}}"  #516 (line in Coconut source)
        _coconut_case_handle_1 = _coconut_sentinel  #517 (line in Coconut source)
        _coconut_where_access_0 = " and ".join(  #519 (line in Coconut source)
            (kind for kind in ("readable", "writable") if getattr(_coconut_case_handle_1, kind)()))  #520 (line in Coconut source)


        return f"{{loc={_location(_coconut_case_handle_1)},type={_coconut_where_access_0},buffering={_show_buffering(_get_buffering(_coconut_case_handle_1))}}}"  #518 (line in Coconut source)

else:  #514 (line in Coconut source)
    @_coconut_match_params('0 handle', {"handle": 'T.Any', "return": 'str'})  #514 (line in Coconut source)
    def _show_handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #514 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #514 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #514 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #514 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #514 (line in Coconut source)
        if not _coconut_match_check_6:  #516 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #516 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)):  #516 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #516 (line in Coconut source)
                if (_closed)(_coconut_match_temp_32):  #516 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_temp_32  #516 (line in Coconut source)
                    if not _coconut_match_kwargs:  #516 (line in Coconut source)
                        _coconut_match_check_6 = True  #516 (line in Coconut source)
            if _coconut_match_check_6:  #516 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #516 (line in Coconut source)

                return f"{{loc={_location(handle)},type=closed}}"  #516 (line in Coconut source)

        if not _coconut_match_check_6:  #517 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #517 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)):  #517 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #517 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_temp_33  #517 (line in Coconut source)
                if not _coconut_match_kwargs:  #517 (line in Coconut source)
                    _coconut_match_check_6 = True  #517 (line in Coconut source)
            if _coconut_match_check_6:  #517 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #517 (line in Coconut source)

                _coconut_where_access_0 = " and ".join(  #519 (line in Coconut source)
                    (kind for kind in ("readable", "writable") if getattr(handle, kind)()))  #520 (line in Coconut source)


                return f"{{loc={_location(handle)},type={_coconut_where_access_0},buffering={_show_buffering(_get_buffering(handle))}}}"  #518 (line in Coconut source)


        if _coconut_match_check_6 is False:  #514 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_handle', _coconut_match_args, _coconut_match_kwargs)  #514 (line in Coconut source)




def _location(handle: T.Any) -> str:  #524 (line in Coconut source)
    return (repr(handle)  #525 (line in Coconut source)
        if (isinstance)(handle, _StdHandle)  #526 (line in Coconut source)
        else str(getattr(handle, "name", handle)))  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_location)  #524 (line in Coconut source)


@_coconut_tco  #531 (line in Coconut source)
def hShow(handle: T.Any) -> IO[str]:  #531 (line in Coconut source)
    """
    hShow :: Handle -> IO String
    -- describes the handle's current state, for debugging
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _show_handle(handle))  #536 (line in Coconut source)


# Text encodings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hShow)  #531 (line in Coconut source)


class TextEncoding(_coconut.NamedTuple("TextEncoding", [("textEncodingName", 'str'), ("codec", 'str'), ("errors", 'str')])):  #542 (line in Coconut source)
    """
    data TextEncoding
    -- how a text handle's characters are stored as bytes: a name, the
    --  Python codec it stands for, and what to do with characters that it
    --  can't encode or decode
    """  #548 (line in Coconut source)
    __slots__ = ()  #542 (line in Coconut source)
    _coconut_is_data = True  #542 (line in Coconut source)
    __match_args__ = ('textEncodingName', 'codec', 'errors')  #542 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #542 (line in Coconut source)
    def __eq__(self, other):  #542 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #542 (line in Coconut source)
    def __hash__(self):  #542 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #542 (line in Coconut source)
    if not TYPE_CHECKING:  #542 (line in Coconut source)
        textEncodingName: str  #542 (line in Coconut source)
        codec: str  #542 (line in Coconut source)
        errors: str  #542 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #542 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #542 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #542 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #542 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #542 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (textEncodingName, codec, errors,) = _coconut.data_field_getters(3)  #542 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #542 (line in Coconut source)
    def __new__(cls, textEncodingName: str, codec: str, errors: str="strict"):  #542 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (textEncodingName, codec, errors))  #542 (line in Coconut source)
    if not TYPE_CHECKING:  #542 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #542 (line in Coconut source)
        _field_defaults = {"errors": __new__.__defaults__[0]}  #542 (line in Coconut source)

    def __show__(self) -> str:  #549 (line in Coconut source)
        return self.textEncodingName  #549 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('textEncodingName', 'codec', 'errors'))  #549 (line in Coconut source)

latin1 = TextEncoding("ISO-8859-1", "latin-1")  #552 (line in Coconut source)
utf8 = TextEncoding("UTF-8", "utf-8")  #553 (line in Coconut source)
utf8_bom = TextEncoding("UTF-8BOM", "utf-8-sig")  #554 (line in Coconut source)
utf16 = TextEncoding("UTF-16", "utf-16")  #555 (line in Coconut source)
utf16le = TextEncoding("UTF-16LE", "utf-16-le")  #556 (line in Coconut source)
utf16be = TextEncoding("UTF-16BE", "utf-16-be")  #557 (line in Coconut source)
utf32 = TextEncoding("UTF-32", "utf-32")  #558 (line in Coconut source)
utf32le = TextEncoding("UTF-32LE", "utf-32-le")  #559 (line in Coconut source)
utf32be = TextEncoding("UTF-32BE", "utf-32-be")  #560 (line in Coconut source)
#: -- each character is one byte
char8 = TextEncoding("binary", "latin-1")  #562 (line in Coconut source)
#: -- the encoding that openFile and readFile use
localeEncoding = (lambda codec: TextEncoding(codec, codec))(  #564 (line in Coconut source)
    _locale.getpreferredencoding(False))  #565 (line in Coconut source)

#: GHC's suffixes for encoding names, as Python's error handlers
_error_suffixes: T.Dict[str, str] = {  #569 (line in Coconut source)
    "": "strict",  #570 (line in Coconut source)
    "IGNORE": "ignore",  #571 (line in Coconut source)
    "TRANSLIT": "replace",  #572 (line in Coconut source)
    "ROUNDTRIP": "surrogateescape"}  #573 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #569 (line in Coconut source)


def _make_encoding(name: str) -> TextEncoding:  #577 (line in Coconut source)
    codec, _, suffix = name.partition("//")  #578 (line in Coconut source)
    if suffix not in _error_suffixes or safe_call("".encode, codec).error is not None:  #579 (line in Coconut source)
        raise _io_error(InvalidArgument(), "mkTextEncoding", f"unknown encoding: {name}")  #580 (line in Coconut source)
    return TextEncoding(name, codec, _error_suffixes[suffix])  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_encoding)  #577 (line in Coconut source)


@_coconut_tco  #584 (line in Coconut source)
def mkTextEncoding(name: str) -> IO[TextEncoding]:  #584 (line in Coconut source)
    """
    mkTextEncoding :: String -> IO TextEncoding
    -- the encoding called name, which can end in //IGNORE (to skip invalid
    --  characters), //TRANSLIT (to replace them), or //ROUNDTRIP
    """  #589 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _make_encoding(name))  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkTextEncoding)  #584 (line in Coconut source)


if TYPE_CHECKING:  #593 (line in Coconut source)
    def _reconfigure(handle: T.Any, location: str, **options: T.Any) -> Unit:  #593 (line in Coconut source)
        """Changes how a text handle translates text (which Python doesn't allow after reading from it)."""  #593 (line in Coconut source)

        _coconut_case_handle_2 = handle  #596 (line in Coconut source)
        if not (hasattr)(_file(_coconut_case_handle_2, location), "reconfigure"):  #596 (line in Coconut source)
            raise _io_error(  #597 (line in Coconut source)
                UnsupportedOperation(), location, "not a text file handle", _coconut_case_handle_2)  #598 (line in Coconut source)
        return ((() if  #600 (line in Coconut source)
            (__coconut_none_coalesce_0__ := _file(handle, location).reconfigure(**options)) is None else __coconut_none_coalesce_0__))  #601 (line in Coconut source)


else:  #593 (line in Coconut source)
    @_coconut_match_params('0 handle, location, **options', {"handle": 'T.Any', "location": 'str', "options": 'T.Any', "return": 'Unit'})  #593 (line in Coconut source)
    def _reconfigure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #593 (line in Coconut source)
        """Changes how a text handle translates text (which Python doesn't allow after reading from it)."""  #593 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #593 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #593 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #593 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #593 (line in Coconut source)
        if not _coconut_match_check_7:  #596 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #596 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("location" in _coconut_match_kwargs)):  #596 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #596 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("location")  #596 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_temp_34  #596 (line in Coconut source)
                _coconut_match_set_name_location = _coconut_match_temp_35  #596 (line in Coconut source)
                _coconut_match_check_7 = True  #596 (line in Coconut source)
            if _coconut_match_check_7:  #596 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #596 (line in Coconut source)
                location = _coconut_match_set_name_location  #596 (line in Coconut source)
                if not (hasattr)(_file(handle, location), "reconfigure"):  #596 (line in Coconut source)

                    raise _io_error(  #597 (line in Coconut source)
                        UnsupportedOperation(), location, "not a text file handle", handle)  #598 (line in Coconut source)
                else:  #596 (line in Coconut source)
                    _coconut_match_check_7 = False  #596 (line in Coconut source)

        if not _coconut_match_check_7:  #600 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #600 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("location" in _coconut_match_kwargs)):  #600 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #600 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("location")  #600 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_temp_36  #600 (line in Coconut source)
                _coconut_match_set_name_location = _coconut_match_temp_37  #600 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_kwargs  #600 (line in Coconut source)
                _coconut_match_check_7 = True  #600 (line in Coconut source)
            if _coconut_match_check_7:  #600 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #600 (line in Coconut source)
                location = _coconut_match_set_name_location  #600 (line in Coconut source)
                options = _coconut_match_set_name_options  #600 (line in Coconut source)

                return ((() if (__coconut_none_coalesce_0__ := _file(handle, location).reconfigure(**options)) is None else __coconut_none_coalesce_0__))  #601 (line in Coconut source)



        if _coconut_match_check_7 is False:  #593 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reconfigure', _coconut_match_args)  #593 (line in Coconut source)




@_coconut_tco  #605 (line in Coconut source)
def hSetEncoding(handle: T.Any, encoding: TextEncoding) -> IO[Unit]:  #605 (line in Coconut source)
    """
    hSetEncoding :: Handle -> TextEncoding -> IO ()
    -- (Python only allows this before anything is read from the handle)
    """  #609 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #610 (line in Coconut source)
        lambda: _reconfigure(  #611 (line in Coconut source)
            handle, "hSetEncoding", encoding=encoding.codec, errors=encoding.errors))  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetEncoding)  #605 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def _get_encoding(file: T.Any) -> Maybe[TextEncoding]:  #617 (line in Coconut source)
    codec = getattr(file, "encoding", None)  #618 (line in Coconut source)
    if codec is None:  #621 (line in Coconut source)
        return nothing  #620 (line in Coconut source)
    return _coconut_tail_call_of(Just)(TextEncoding(codec, codec, file.errors or "strict"))  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_encoding)  #617 (line in Coconut source)


@_coconut_tco  #626 (line in Coconut source)
def hGetEncoding(handle: T.Any) -> IO[Maybe[TextEncoding]]:  #626 (line in Coconut source)
    """
    hGetEncoding :: Handle -> IO (Maybe TextEncoding)
    -- Nothing for a binary handle
    """  #630 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_encoding(_file(handle, "hGetEncoding")))  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetEncoding)  #626 (line in Coconut source)


@_coconut_tco  #634 (line in Coconut source)
def hSetBinaryMode(handle: T.Any, binary: bool) -> IO[Unit]:  #634 (line in Coconut source)
    """
    hSetBinaryMode :: Handle -> Bool -> IO ()
    -- in binary mode, a text handle's characters are its bytes, and
    --  newlines aren't translated
    """  #639 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (  #640 (line in Coconut source)
        _reconfigure(  #641 (line in Coconut source)
            handle, "hSetBinaryMode", encoding=char8.codec, errors="strict", newline="")  #642 (line in Coconut source)
        if binary  #644 (line in Coconut source)
        else _reconfigure(  #645 (line in Coconut source)
            handle,  #646 (line in Coconut source)
            "hSetBinaryMode",  #647 (line in Coconut source)
            encoding=localeEncoding.codec,  #648 (line in Coconut source)
            errors="strict",  #649 (line in Coconut source)
            newline=None)))  #650 (line in Coconut source)


# Newlines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetBinaryMode)  #634 (line in Coconut source)


class _coconut_union_Newline(_coconut.union_base):  #658 (line in Coconut source)
    """
    data Newline = LF | CRLF
    """  #661 (line in Coconut source)
    __slots__ = ()  #658 (line in Coconut source)
    if TYPE_CHECKING:  #658 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LF], _coconut.typing.Type[CRLF]], ...]]'  #658 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Newline]]'  #658 (line in Coconut source)
    else:  #658 (line in Coconut source)
        _coconut_union_variants = ('LF', 'CRLF')  #658 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Newline = _coconut.class_named(_coconut_py_str('Newline'))(_coconut_union_Newline)  #658 (line in Coconut source)
class LF(_coconut_union_Newline, _coconut.collections.namedtuple("LF", ()), _coconut.union_variant):  #662 (line in Coconut source)
    __slots__ = ()  #662 (line in Coconut source)
    _coconut_is_data = True  #662 (line in Coconut source)
    __match_args__ = ()  #662 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #662 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #662 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #662 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #662 (line in Coconut source)
    def __eq__(self, other):  #662 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #662 (line in Coconut source)
    def __hash__(self):  #662 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #662 (line in Coconut source)
    if not TYPE_CHECKING:  #662 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #662 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #662 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #662 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #662 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #662 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #662 (line in Coconut source)

class CRLF(_coconut_union_Newline, _coconut.collections.namedtuple("CRLF", ()), _coconut.union_variant):  #663 (line in Coconut source)
    __slots__ = ()  #663 (line in Coconut source)
    _coconut_is_data = True  #663 (line in Coconut source)
    __match_args__ = ()  #663 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #663 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #663 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #663 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #663 (line in Coconut source)
    def __eq__(self, other):  #663 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #663 (line in Coconut source)
    def __hash__(self):  #663 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #663 (line in Coconut source)
    if not TYPE_CHECKING:  #663 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #663 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #663 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #663 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #663 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #663 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #663 (line in Coconut source)



if TYPE_CHECKING:  #658 (line in Coconut source)
    Newline = LF | CRLF  #658 (line in Coconut source)
else:  #658 (line in Coconut source)
    _coconut_union_Newline.__union_variants__ = (LF, CRLF)  #658 (line in Coconut source)
    _coconut_union_Newline.__union__ = _coconut_union_Newline  #658 (line in Coconut source)
    Newline = _coconut_union_Newline  #658 (line in Coconut source)

class NewlineMode(_coconut.NamedTuple("NewlineMode", [("inputNL", 'Newline'), ("outputNL", 'Newline')])):  #666 (line in Coconut source)
    """
    data NewlineMode = NewlineMode {inputNL :: Newline, outputNL :: Newline}
    -- which newlines in a file "\n" stands for, when reading and writing
    """  #670 (line in Coconut source)


    __slots__ = ()  #666 (line in Coconut source)
    _coconut_is_data = True  #666 (line in Coconut source)
    __match_args__ = ('inputNL', 'outputNL')  #666 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #666 (line in Coconut source)
    def __eq__(self, other):  #666 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #666 (line in Coconut source)
    def __hash__(self):  #666 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #666 (line in Coconut source)
    if not TYPE_CHECKING:  #666 (line in Coconut source)
        inputNL: Newline  #666 (line in Coconut source)
        outputNL: Newline  #666 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #666 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #666 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #666 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #666 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #666 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inputNL, outputNL,) = _coconut.data_field_getters(2)  #666 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #666 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inputNL', 'outputNL'))  #666 (line in Coconut source)

nativeNewline: Newline = CRLF() if _os.linesep == "\r\n" else LF()  #673 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #673 (line in Coconut source)
universalNewlineMode = NewlineMode(CRLF(), nativeNewline)  #674 (line in Coconut source)
nativeNewlineMode = NewlineMode(nativeNewline, nativeNewline)  #675 (line in Coconut source)
noNewlineTranslation = NewlineMode(LF(), LF())  #676 (line in Coconut source)


if TYPE_CHECKING:  #679 (line in Coconut source)
    def _python_newline(mode: NewlineMode, readable: bool, writable: bool) -> _coconut.typing.Optional[str]:  #679 (line in Coconut source)
        """Python's newline argument for a mode, for reading (if readable) and writing (if writable)."""  #679 (line in Coconut source)

        if _coconut.isinstance(mode, NewlineMode) and _coconut.isinstance(mode.inputNL, LF) and _coconut.isinstance(mode.outputNL, LF) and _coconut.bool():  #682 (line in Coconut source)
            return "\n"  #682 (line in Coconut source)
        if _coconut.isinstance(mode, NewlineMode) and _coconut.isinstance(mode.inputNL, CRLF) and _coconut.bool():  #683 (line in Coconut source)
            out = mode.outputNL  #683 (line in Coconut source)
            if out == nativeNewline:  #683 (line in Coconut source)
                return None  #683 (line in Coconut source)
        if _coconut.isinstance(mode, NewlineMode) and _coconut.isinstance(mode.inputNL, LF) and _coconut.isinstance(writable, _coconut.bool) and writable is False and _coconut.bool():  #684 (line in Coconut source)
            return "\n"  #684 (line in Coconut source)
        if _coconut.isinstance(mode, NewlineMode) and _coconut.isinstance(mode.inputNL, CRLF) and _coconut.isinstance(writable, _coconut.bool) and writable is False and _coconut.bool():  #685 (line in Coconut source)
            return None  #685 (line in Coconut source)
        if _coconut.isinstance(mode, NewlineMode) and _coconut.isinstance(mode.outputNL, LF) and _coconut.isinstance(readable, _coconut.bool) and readable is False and _coconut.bool():  #686 (line in Coconut source)
            return "\n"  #686 (line in Coconut source)
        if _coconut.isinstance(mode, NewlineMode) and _coconut.isinstance(mode.outputNL, CRLF) and _coconut.isinstance(readable, _coconut.bool) and readable is False and _coconut.bool():  #687 (line in Coconut source)
            return "\r\n"  #687 (line in Coconut source)
        raise _io_error(  #689 (line in Coconut source)
            UnsupportedOperation(),  #690 (line in Coconut source)
            "hSetNewlineMode",  #691 (line in Coconut source)
            "a handle for both reading and writing has to translate both")  #692 (line in Coconut source)


else:  #679 (line in Coconut source)
    @_coconut_match_params('3 mode, readable, writable', {"mode": 'NewlineMode', "readable": 'bool', "writable": 'bool', "return": '_coconut.typing.Optional[str]'})  #679 (line in Coconut source)
    def _python_newline(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #679 (line in Coconut source)
        """Python's newline argument for a mode, for reading (if readable) and writing (if writable)."""  #679 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #679 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #679 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #679 (line in Coconut source)
        if not _coconut_match_check_8:  #682 (line in Coconut source)
            if _coconut_match_args_len == 3:  #682 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #682 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, NewlineMode):  #682 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is NewlineMode and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, NewlineMode, 'NewlineMode', 2)  #682 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #682 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39[0]  #682 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_39[1]  #682 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_40, LF)) and (_coconut.isinstance(_coconut_match_temp_41, LF)):  #682 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is LF and _coconut.len(_coconut_match_temp_40) == 0 else _coconut_match_data_fields(_coconut_match_temp_40, LF, 'LF', 0)  #682 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is LF and _coconut.len(_coconut_match_temp_41) == 0 else _coconut_match_data_fields(_coconut_match_temp_41, LF, 'LF', 0)  #682 (line in Coconut source)
                            if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_43 is not None):  #682 (line in Coconut source)
                                if not _coconut_match_kwargs:  #682 (line in Coconut source)
                                    _coconut_match_check_8 = True  #682 (line in Coconut source)
            if _coconut_match_check_8:  #682 (line in Coconut source)

                return "\n"  #682 (line in Coconut source)

        if not _coconut_match_check_8:  #683 (line in Coconut source)
            if _coconut_match_args_len == 3:  #683 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #683 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, NewlineMode):  #683 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is NewlineMode and _coconut.len(_coconut_match_temp_44) == 2 else _coconut_match_data_fields(_coconut_match_temp_44, NewlineMode, 'NewlineMode', 2)  #683 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #683 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_temp_45[0]  #683 (line in Coconut source)
                        _coconut_match_set_name_out = _coconut_match_temp_45[1]  #683 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_46, CRLF):  #683 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is CRLF and _coconut.len(_coconut_match_temp_46) == 0 else _coconut_match_data_fields(_coconut_match_temp_46, CRLF, 'CRLF', 0)  #683 (line in Coconut source)
                            if _coconut_match_temp_47 is not None:  #683 (line in Coconut source)
                                if not _coconut_match_kwargs:  #683 (line in Coconut source)
                                    _coconut_match_check_8 = True  #683 (line in Coconut source)
            if _coconut_match_check_8:  #683 (line in Coconut source)
                out = _coconut_match_set_name_out  #683 (line in Coconut source)
                if out == nativeNewline:  #683 (line in Coconut source)

                    return None  #683 (line in Coconut source)
                else:  #683 (line in Coconut source)
                    _coconut_match_check_8 = False  #683 (line in Coconut source)

        if not _coconut_match_check_8:  #684 (line in Coconut source)
            if _coconut_match_args_len == 3:  #684 (line in Coconut source)
                if _coconut_match_args[2] is False:  #684 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0]  #684 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_48, NewlineMode):  #684 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is NewlineMode and _coconut.len(_coconut_match_temp_48) == 2 else _coconut_match_data_fields(_coconut_match_temp_48, NewlineMode, 'NewlineMode', 2)  #684 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #684 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_temp_49[0]  #684 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_50, LF):  #684 (line in Coconut source)
                                _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is LF and _coconut.len(_coconut_match_temp_50) == 0 else _coconut_match_data_fields(_coconut_match_temp_50, LF, 'LF', 0)  #684 (line in Coconut source)
                                if _coconut_match_temp_51 is not None:  #684 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #684 (line in Coconut source)
                                        _coconut_match_check_8 = True  #684 (line in Coconut source)
            if _coconut_match_check_8:  #684 (line in Coconut source)

                return "\n"  #684 (line in Coconut source)

        if not _coconut_match_check_8:  #685 (line in Coconut source)
            if _coconut_match_args_len == 3:  #685 (line in Coconut source)
                if _coconut_match_args[2] is False:  #685 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #685 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, NewlineMode):  #685 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is NewlineMode and _coconut.len(_coconut_match_temp_52) == 2 else _coconut_match_data_fields(_coconut_match_temp_52, NewlineMode, 'NewlineMode', 2)  #685 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #685 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_match_temp_53[0]  #685 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_54, CRLF):  #685 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is CRLF and _coconut.len(_coconut_match_temp_54) == 0 else _coconut_match_data_fields(_coconut_match_temp_54, CRLF, 'CRLF', 0)  #685 (line in Coconut source)
                                if _coconut_match_temp_55 is not None:  #685 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #685 (line in Coconut source)
                                        _coconut_match_check_8 = True  #685 (line in Coconut source)
            if _coconut_match_check_8:  #685 (line in Coconut source)

                return None  #685 (line in Coconut source)

        if not _coconut_match_check_8:  #686 (line in Coconut source)
            if _coconut_match_args_len == 3:  #686 (line in Coconut source)
                if _coconut_match_args[1] is False:  #686 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #686 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, NewlineMode):  #686 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is NewlineMode and _coconut.len(_coconut_match_temp_56) == 2 else _coconut_match_data_fields(_coconut_match_temp_56, NewlineMode, 'NewlineMode', 2)  #686 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #686 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_match_temp_57[1]  #686 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_58, LF):  #686 (line in Coconut source)
                                _coconut_match_temp_59 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is LF and _coconut.len(_coconut_match_temp_58) == 0 else _coconut_match_data_fields(_coconut_match_temp_58, LF, 'LF', 0)  #686 (line in Coconut source)
                                if _coconut_match_temp_59 is not None:  #686 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #686 (line in Coconut source)
                                        _coconut_match_check_8 = True  #686 (line in Coconut source)
            if _coconut_match_check_8:  #686 (line in Coconut source)

                return "\n"  #686 (line in Coconut source)

        if not _coconut_match_check_8:  #687 (line in Coconut source)
            if _coconut_match_args_len == 3:  #687 (line in Coconut source)
                if _coconut_match_args[1] is False:  #687 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0]  #687 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, NewlineMode):  #687 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is NewlineMode and _coconut.len(_coconut_match_temp_60) == 2 else _coconut_match_data_fields(_coconut_match_temp_60, NewlineMode, 'NewlineMode', 2)  #687 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #687 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_61[1]  #687 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_62, CRLF):  #687 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is CRLF and _coconut.len(_coconut_match_temp_62) == 0 else _coconut_match_data_fields(_coconut_match_temp_62, CRLF, 'CRLF', 0)  #687 (line in Coconut source)
                                if _coconut_match_temp_63 is not None:  #687 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #687 (line in Coconut source)
                                        _coconut_match_check_8 = True  #687 (line in Coconut source)
            if _coconut_match_check_8:  #687 (line in Coconut source)

                return "\r\n"  #687 (line in Coconut source)

        if not _coconut_match_check_8:  #688 (line in Coconut source)
            if _coconut_match_args_len == 3:  #688 (line in Coconut source)
                if not _coconut_match_kwargs:  #688 (line in Coconut source)
                    _coconut_match_check_8 = True  #688 (line in Coconut source)
            if _coconut_match_check_8:  #688 (line in Coconut source)

                raise _io_error(  #689 (line in Coconut source)
                    UnsupportedOperation(),  #690 (line in Coconut source)
                    "hSetNewlineMode",  #691 (line in Coconut source)
                    "a handle for both reading and writing has to translate both")  #692 (line in Coconut source)



        if _coconut_match_check_8 is False:  #679 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _python_newline', _coconut_match_args, _coconut_match_kwargs)  #679 (line in Coconut source)




@_coconut_tco  #696 (line in Coconut source)
def _set_newline_mode(handle: T.Any, mode: NewlineMode) -> Unit:  #696 (line in Coconut source)
    file = _file(handle, "hSetNewlineMode")  #697 (line in Coconut source)
    return _coconut_tail_call_of(_reconfigure)(  #698 (line in Coconut source)
        handle,  #699 (line in Coconut source)
        "hSetNewlineMode",  #700 (line in Coconut source)
        newline=_python_newline(mode, file.readable(), file.writable()))  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_newline_mode)  #696 (line in Coconut source)


@_coconut_tco  #705 (line in Coconut source)
def hSetNewlineMode(handle: T.Any, mode: NewlineMode) -> IO[Unit]:  #705 (line in Coconut source)
    """
    hSetNewlineMode :: Handle -> NewlineMode -> IO ()
    -- (reading CRLF newlines also accepts "\n" and "\r", as Python does)
    """  #709 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_newline_mode(handle, mode))  #710 (line in Coconut source)


# Temporary files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetNewlineMode)  #705 (line in Coconut source)


def _open_temp(  #716 (line in Coconut source)
    directory: str,  #717 (line in Coconut source)
    template: str,  #718 (line in Coconut source)
    binary: bool,  #719 (line in Coconut source)
    private: bool) -> (  #720 (line in Coconut source)
    _coconut.typing.Tuple[str, T.Any]):  #721 (line in Coconut source)
    stem, ext = _os.path.splitext(template)  #722 (line in Coconut source)
    fd, path = _tempfile.mkstemp(ext, stem, directory)  #723 (line in Coconut source)
    if not private:  #724 (line in Coconut source)
        umask = _os.umask(0)  #725 (line in Coconut source)
        _os.umask(umask)  #726 (line in Coconut source)
        _os.chmod(path, 0o666 & ~umask)  #727 (line in Coconut source)
    return (path, _os.fdopen(fd, "w+b" if binary else "w+"))  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_temp)  #716 (line in Coconut source)


@_coconut_tco  #731 (line in Coconut source)
def openTempFile(directory: str, template: str) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #731 (line in Coconut source)
    """
    openTempFile :: FilePath -> String -> IO (FilePath, Handle)
    -- creates a file in dir with a new name like template's, readable only
    --  by its owner, and opens it for reading and writing; e.g.
    --  openTempFile("/tmp", "foo.ext") makes something like /tmp/fooXYZ.ext.
    --  Deleting it is up to you
    """  #738 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, False, True))  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openTempFile)  #731 (line in Coconut source)


@_coconut_tco  #742 (line in Coconut source)
def openBinaryTempFile(directory: str, template: str) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #742 (line in Coconut source)
    """
    openBinaryTempFile :: FilePath -> String -> IO (FilePath, Handle)
    """  #745 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, True, True))  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryTempFile)  #742 (line in Coconut source)


@_coconut_tco  #749 (line in Coconut source)
def openTempFileWithDefaultPermissions(  #749 (line in Coconut source)
    directory: str,  #750 (line in Coconut source)
    template: str  #751 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #752 (line in Coconut source)
    """
    openTempFileWithDefaultPermissions :: FilePath -> String -> IO (FilePath, Handle)
    """  #755 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, False, False))  #756 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openTempFileWithDefaultPermissions)  #749 (line in Coconut source)


@_coconut_tco  #759 (line in Coconut source)
def openBinaryTempFileWithDefaultPermissions(  #759 (line in Coconut source)
    directory: str,  #760 (line in Coconut source)
    template: str  #761 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #762 (line in Coconut source)
    """
    openBinaryTempFileWithDefaultPermissions :: FilePath -> String -> IO (FilePath, Handle)
    """  #765 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, True, False))  #766 (line in Coconut source)


# Terminals:


#: the termios module, where there is one (not on Windows)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryTempFileWithDefaultPermissions)  #759 (line in Coconut source)


_termios: T.Any = safe_call(_importlib.import_module, "termios").result_or(None)  #773 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #773 (line in Coconut source)


@_coconut_tco  #776 (line in Coconut source)
def _termios_attrs(handle: T.Any) -> T.Any:  #776 (line in Coconut source)
    """The handle's terminal attributes, or None if it isn't a terminal (or termios is missing)."""  #777 (line in Coconut source)
    if _termios is not None and (hasattr)(handle, "isatty") and handle.isatty():  #780 (line in Coconut source)
        return _coconut_tail_call_of(_termios.tcgetattr)(  #778 (line in Coconut source)
            handle.fileno())  #779 (line in Coconut source)
    return None  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_termios_attrs)  #776 (line in Coconut source)


def _get_echo(handle: T.Any) -> bool:  #783 (line in Coconut source)
    _coconut_where_attrs_0 = _termios_attrs(handle)  #785 (line in Coconut source)


    return _coconut_where_attrs_0 is None or bool(_coconut_where_attrs_0[3] & _termios.ECHO)  #784 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_echo)  #783 (line in Coconut source)


@_coconut_tco  #788 (line in Coconut source)
def hGetEcho(handle: T.Any) -> IO[bool]:  #788 (line in Coconut source)
    """
    hGetEcho :: Handle -> IO Bool
    -- whether the terminal echoes input (True for handles that aren't terminals)
    """  #792 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_echo(handle))  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetEcho)  #788 (line in Coconut source)


def _set_echo(handle: T.Any, echo: bool) -> (_coconut.typing.Tuple[()]):  #796 (line in Coconut source)
    attrs = _termios_attrs(handle)  #797 (line in Coconut source)
    if attrs is not None:  #798 (line in Coconut source)
        lflag = attrs[3] | _termios.ECHO if echo else attrs[3] & ~_termios.ECHO  #799 (line in Coconut source)
        _termios.tcsetattr(  #800 (line in Coconut source)
            handle.fileno(), _termios.TCSANOW, attrs[:3] + [lflag,] + attrs[4:])  #801 (line in Coconut source)
    return ()  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_echo)  #796 (line in Coconut source)


@_coconut_tco  #806 (line in Coconut source)
def hSetEcho(handle: T.Any, echo: bool) -> IO[Unit]:  #806 (line in Coconut source)
    """
    hSetEcho :: Handle -> Bool -> IO ()
    -- turns terminal echo on or off (does nothing for handles that aren't
    --  terminals), as for reading a password
    """  #811 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_echo(handle, echo))  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetEcho)  #806 (line in Coconut source)


__all__ = [  #815 (line in Coconut source)
    "IO",  #816 (line in Coconut source)
    "asIO",  #817 (line in Coconut source)
    "unIO",  #818 (line in Coconut source)
    "runIO",  #819 (line in Coconut source)
    "fixIO",  #820 (line in Coconut source)
    "putStr",  #821 (line in Coconut source)
    "putChar",  #822 (line in Coconut source)
    "putStrLn",  #823 (line in Coconut source)
    "print",  #824 (line in Coconut source)
    "getChar",  #825 (line in Coconut source)
    "getLine",  #826 (line in Coconut source)
    "getContents",  #827 (line in Coconut source)
    "interact",  #828 (line in Coconut source)
    "readIO",  #829 (line in Coconut source)
    "readLn",  #830 (line in Coconut source)
    "FilePath",  #831 (line in Coconut source)
    "readFile",  #832 (line in Coconut source)
    "readFile_",  #833 (line in Coconut source)
    "writeFile",  #834 (line in Coconut source)
    "appendFile",  #835 (line in Coconut source)
    "IOError",  #836 (line in Coconut source)
    "ioError",  #837 (line in Coconut source)
    "userError",  #838 (line in Coconut source)
    "Handle",  #839 (line in Coconut source)
    "stdin",  #840 (line in Coconut source)
    "stdout",  #841 (line in Coconut source)
    "stderr",  #842 (line in Coconut source)
    "IOMode",  #843 (line in Coconut source)
    "ReadMode",  #844 (line in Coconut source)
    "WriteMode",  #845 (line in Coconut source)
    "AppendMode",  #846 (line in Coconut source)
    "ReadWriteMode",  #847 (line in Coconut source)
    "BufferMode",  #848 (line in Coconut source)
    "NoBuffering",  #849 (line in Coconut source)
    "LineBuffering",  #850 (line in Coconut source)
    "BlockBuffering",  #851 (line in Coconut source)
    "openFile",  #852 (line in Coconut source)
    "openBinaryFile",  #853 (line in Coconut source)
    "hClose",  #854 (line in Coconut source)
    "withFile",  #855 (line in Coconut source)
    "hGetLine",  #856 (line in Coconut source)
    "hGetContents",  #857 (line in Coconut source)
    "hGetContents_",  #858 (line in Coconut source)
    "hGetChar",  #859 (line in Coconut source)
    "hIsEOF",  #860 (line in Coconut source)
    "isEOF",  #861 (line in Coconut source)
    "hPutStr",  #862 (line in Coconut source)
    "hPutStrLn",  #863 (line in Coconut source)
    "hPutChar",  #864 (line in Coconut source)
    "hPrint",  #865 (line in Coconut source)
    "hFlush",  #866 (line in Coconut source)
    "hSetBuffering",  #867 (line in Coconut source)
    "hGetEcho",  #868 (line in Coconut source)
    "hSetEcho",  #869 (line in Coconut source)
    "getContents_",  #870 (line in Coconut source)
    "withBinaryFile",  #871 (line in Coconut source)
    "hLookAhead",  #872 (line in Coconut source)
    "hWaitForInput",  #873 (line in Coconut source)
    "hReady",  #874 (line in Coconut source)
    "hGetBuffering",  #875 (line in Coconut source)
    "SeekMode",  #876 (line in Coconut source)
    "AbsoluteSeek",  #877 (line in Coconut source)
    "RelativeSeek",  #878 (line in Coconut source)
    "SeekFromEnd",  #879 (line in Coconut source)
    "hTell",  #880 (line in Coconut source)
    "hSeek",  #881 (line in Coconut source)
    "HandlePosn",  #882 (line in Coconut source)
    "hGetPosn",  #883 (line in Coconut source)
    "hSetPosn",  #884 (line in Coconut source)
    "hFileSize",  #885 (line in Coconut source)
    "hSetFileSize",  #886 (line in Coconut source)
    "hIsOpen",  #887 (line in Coconut source)
    "hIsClosed",  #888 (line in Coconut source)
    "hIsReadable",  #889 (line in Coconut source)
    "hIsWritable",  #890 (line in Coconut source)
    "hIsSeekable",  #891 (line in Coconut source)
    "hIsTerminalDevice",  #892 (line in Coconut source)
    "hShow",  #893 (line in Coconut source)
    "TextEncoding",  #894 (line in Coconut source)
    "latin1",  #895 (line in Coconut source)
    "utf8",  #896 (line in Coconut source)
    "utf8_bom",  #897 (line in Coconut source)
    "utf16",  #898 (line in Coconut source)
    "utf16le",  #899 (line in Coconut source)
    "utf16be",  #900 (line in Coconut source)
    "utf32",  #901 (line in Coconut source)
    "utf32le",  #902 (line in Coconut source)
    "utf32be",  #903 (line in Coconut source)
    "char8",  #904 (line in Coconut source)
    "localeEncoding",  #905 (line in Coconut source)
    "mkTextEncoding",  #906 (line in Coconut source)
    "hSetEncoding",  #907 (line in Coconut source)
    "hGetEncoding",  #908 (line in Coconut source)
    "hSetBinaryMode",  #909 (line in Coconut source)
    "Newline",  #910 (line in Coconut source)
    "LF",  #911 (line in Coconut source)
    "CRLF",  #912 (line in Coconut source)
    "NewlineMode",  #913 (line in Coconut source)
    "nativeNewline",  #914 (line in Coconut source)
    "universalNewlineMode",  #915 (line in Coconut source)
    "nativeNewlineMode",  #916 (line in Coconut source)
    "noNewlineTranslation",  #917 (line in Coconut source)
    "hSetNewlineMode",  #918 (line in Coconut source)
    "openTempFile",  #919 (line in Coconut source)
    "openBinaryTempFile",  #920 (line in Coconut source)
    "openTempFileWithDefaultPermissions",  #921 (line in Coconut source)
    "openBinaryTempFileWithDefaultPermissions"]  #922 (line in Coconut source)
