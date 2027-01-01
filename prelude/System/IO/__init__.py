#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa59902f6

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
import tempfile as _tempfile  #17 (line in Coconut source)

from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.io import asIO  #19 (line in Coconut source)
from prelude.base.io import unIO  #19 (line in Coconut source)
from prelude.base.io import runIO  #19 (line in Coconut source)
from prelude.base.io import fixIO  #19 (line in Coconut source)
from prelude.base.io import putStr  #19 (line in Coconut source)
from prelude.base.io import putChar  #19 (line in Coconut source)
from prelude.base.io import putStrLn  #19 (line in Coconut source)
from prelude.base.io import print  #19 (line in Coconut source)
from prelude.base.io import getChar  #19 (line in Coconut source)
from prelude.base.io import getLine  #19 (line in Coconut source)
from prelude.base.io import getContents  #19 (line in Coconut source)
from prelude.base.io import interact  #19 (line in Coconut source)
from prelude.base.io import readIO  #19 (line in Coconut source)
from prelude.base.io import readLn  #19 (line in Coconut source)
from prelude.base.io import FilePath  #19 (line in Coconut source)
from prelude.base.io import readFile  #19 (line in Coconut source)
from prelude.base.io import writeFile  #19 (line in Coconut source)
from prelude.base.io import appendFile  #19 (line in Coconut source)
from prelude.base.io import IOError  #19 (line in Coconut source)
from prelude.base.io import ioError  #19 (line in Coconut source)
from prelude.base.io import userError  #19 (line in Coconut source)
from prelude.base.io import stdin  #19 (line in Coconut source)
from prelude.base.io import stdout  #19 (line in Coconut source)
from prelude.base.io import stderr  #19 (line in Coconut source)
from prelude.base.io import _StdHandle  #19 (line in Coconut source)
from prelude.base.io import _ahead  #19 (line in Coconut source)
from prelude.base.io import _file  #19 (line in Coconut source)
from prelude.base.io import _read_all  #19 (line in Coconut source)
from prelude.base.io import _read_char  #19 (line in Coconut source)
from prelude.base.io import _read_line  #19 (line in Coconut source)
from prelude.base.io import _throw_eof  #19 (line in Coconut source)
from prelude.base.io import _write  #19 (line in Coconut source)
from prelude.base.windows import can_read  #54 (line in Coconut source)
from prelude.base.windows import is_pipe  #54 (line in Coconut source)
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
    IOMode: _coconut.typing.TypeAlias = ReadMode | WriteMode | AppendMode | ReadWriteMode  #69 (line in Coconut source)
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
    BufferMode: _coconut.typing.TypeAlias = NoBuffering | LineBuffering | BlockBuffering  #79 (line in Coconut source)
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


def _is_pipe(file: T.Any) -> bool:  #186 (line in Coconut source)
    try:  #187 (line in Coconut source)
        return is_pipe(file.fileno())  #188 (line in Coconut source)
    except (OSError, ValueError):  #189 (line in Coconut source)
        # (such as a file in memory)
        return False  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_pipe)  #186 (line in Coconut source)


def _can_seek(file: T.Any) -> bool:  #194 (line in Coconut source)
    """Whether file can go back to where it was (on Windows, pipes only say that they can)."""  #195 (line in Coconut source)
    return file.seekable() and not (_os.name == "nt" and _is_pipe(file))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_seek)  #194 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    def _peek_char(file: T.Any) -> T.Any:  #199 (line in Coconut source)
        """The next character (or byte) of file, or "" at its end, leaving it to be read."""  #199 (line in Coconut source)

        _coconut_case_file_0 = file  #202 (line in Coconut source)
        if _can_seek(_coconut_case_file_0):  #202 (line in Coconut source)
            pos = _coconut_case_file_0.tell()  #203 (line in Coconut source)
            _coconut_case_c_0 = _coconut_case_file_0.read(1)  #204 (line in Coconut source)
            _coconut_case_file_0.seek(pos)  #205 (line in Coconut source)
            return _coconut_case_c_0  #206 (line in Coconut source)
        _coconut_case_file_1 = _coconut_sentinel  #207 (line in Coconut source)
        if _ahead.get(_coconut_case_file_1):  #207 (line in Coconut source)
            return _ahead[_coconut_case_file_1]  #207 (line in Coconut source)
        _coconut_case_file_2 = _coconut_sentinel  #208 (line in Coconut source)
        if (hasattr)(_coconut_case_file_2, "peek"):  #208 (line in Coconut source)
            return (bytes)(_coconut_iter_getitem(_coconut_case_file_2.peek(1), _coconut.slice(None, 1)))  #208 (line in Coconut source)
        # (as long as no text has been decoded from the pipe, its bytes can stay in its buffer)
        _coconut_case_file_3 = _coconut_sentinel  #210 (line in Coconut source)
        if _coconut_case_file_3 not in _ahead and not _coconut_case_file_3.buffer.peek(1):  #210 (line in Coconut source)
            return ""  #210 (line in Coconut source)
        _coconut_case_file_4 = _coconut_sentinel  #211 (line in Coconut source)
        _coconut_case_c_1 = _coconut_case_file_4.read(1)  #212 (line in Coconut source)
        _ahead[_coconut_case_file_4] = _coconut_case_c_1  # NOQA (the lookahead of a file is part of its position)  #213 (line in Coconut source)
        return _coconut_case_c_1  #214 (line in Coconut source)


else:  #199 (line in Coconut source)
    @_coconut_match_params('0 file', {"file": 'T.Any', "return": 'T.Any'})  #199 (line in Coconut source)
    def _peek_char(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)
        """The next character (or byte) of file, or "" at its end, leaving it to be read."""  #199 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #199 (line in Coconut source)
        if not _coconut_match_check_1:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #202 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_8  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_1 = True  #202 (line in Coconut source)
            if _coconut_match_check_1:  #202 (line in Coconut source)
                file = _coconut_match_set_name_file  #202 (line in Coconut source)
                if _can_seek(file):  #202 (line in Coconut source)

                    pos = file.tell()  #203 (line in Coconut source)
                    c = file.read(1)  #204 (line in Coconut source)
                    file.seek(pos)  #205 (line in Coconut source)
                    return c  #206 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    _coconut_match_check_1 = False  #202 (line in Coconut source)

        if not _coconut_match_check_1:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #207 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_9  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_1 = True  #207 (line in Coconut source)
            if _coconut_match_check_1:  #207 (line in Coconut source)
                file = _coconut_match_set_name_file  #207 (line in Coconut source)
                if _ahead.get(file):  #207 (line in Coconut source)

                    return _ahead[file]  #207 (line in Coconut source)
                else:  #207 (line in Coconut source)
                    _coconut_match_check_1 = False  #207 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #208 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_10  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                file = _coconut_match_set_name_file  #208 (line in Coconut source)
                if (hasattr)(file, "peek"):  #208 (line in Coconut source)

                    return (bytes)(_coconut_iter_getitem(file.peek(1), _coconut.slice(None, 1)))  #208 (line in Coconut source)

                else:  #208 (line in Coconut source)
                    _coconut_match_check_1 = False  #208 (line in Coconut source)

        if not _coconut_match_check_1:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #210 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_11  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_1 = True  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)
                file = _coconut_match_set_name_file  #210 (line in Coconut source)
                if file not in _ahead and not file.buffer.peek(1):  #210 (line in Coconut source)

                    return ""  #210 (line in Coconut source)
                else:  #210 (line in Coconut source)
                    _coconut_match_check_1 = False  #210 (line in Coconut source)

        if not _coconut_match_check_1:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #211 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_12  #211 (line in Coconut source)
                if not _coconut_match_kwargs:  #211 (line in Coconut source)
                    _coconut_match_check_1 = True  #211 (line in Coconut source)
            if _coconut_match_check_1:  #211 (line in Coconut source)
                file = _coconut_match_set_name_file  #211 (line in Coconut source)

                c = file.read(1)  #212 (line in Coconut source)
                _ahead[file] = c  # NOQA (the lookahead of a file is part of its position)  #213 (line in Coconut source)
                return c  #214 (line in Coconut source)



        if _coconut_match_check_1 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _peek_char', _coconut_match_args, _coconut_match_kwargs)  #199 (line in Coconut source)




if TYPE_CHECKING:  #217 (line in Coconut source)
    def _is_eof(file: T.Any) -> bool:  #217 (line in Coconut source)

        _coconut_case_file_5 = file  #219 (line in Coconut source)
        if not _can_seek(_coconut_case_file_5) and (hasattr)(_coconut_case_file_5, "buffer") and _coconut_case_file_5 not in _ahead:  #221 (line in Coconut source)
            return not _coconut_case_file_5.buffer.peek(1)  #222 (line in Coconut source)
        _coconut_case_file_6 = _coconut_sentinel  #223 (line in Coconut source)
        return not _peek_char(_coconut_case_file_6)  #223 (line in Coconut source)


else:  #217 (line in Coconut source)
    @_coconut_match_params('0 file', {"file": 'T.Any', "return": 'bool'})  #217 (line in Coconut source)
    def _is_eof(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #217 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #217 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #217 (line in Coconut source)
        if not _coconut_match_check_2:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #219 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_13  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_2 = True  #219 (line in Coconut source)
            if _coconut_match_check_2:  #219 (line in Coconut source)
                file = _coconut_match_set_name_file  #219 (line in Coconut source)
                if not _can_seek(file) and (hasattr)(file, "buffer") and file not in _ahead:  #221 (line in Coconut source)

                    return not file.buffer.peek(1)  #222 (line in Coconut source)
                else:  #221 (line in Coconut source)
                    _coconut_match_check_2 = False  #219 (line in Coconut source)

        if not _coconut_match_check_2:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #223 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_14  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_2 = True  #223 (line in Coconut source)
            if _coconut_match_check_2:  #223 (line in Coconut source)
                file = _coconut_match_set_name_file  #223 (line in Coconut source)

                return not _peek_char(file)  #223 (line in Coconut source)



        if _coconut_match_check_2 is False:  #217 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_eof', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)




@_coconut_tco  #226 (line in Coconut source)
def hIsEOF(handle: T.Any) -> IO[bool]:  #226 (line in Coconut source)
    """
    hIsEOF :: Handle -> IO Bool
    -- waits for input if there is none yet, as in Haskell
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _is_eof(_file(handle, "hIsEOF")))  #231 (line in Coconut source)


#: isEOF :: IO Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsEOF)  #226 (line in Coconut source)


isEOF: IO[bool] = hIsEOF(stdin)  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #235 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def hLookAhead(handle: T.Any) -> IO[str]:  #238 (line in Coconut source)
    """
    hLookAhead :: Handle -> IO Char
    -- the next character, without reading it
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _peek_char(_file(handle, "hLookAhead")) or _throw_eof("hLookAhead", handle))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hLookAhead)  #238 (line in Coconut source)


def _probe(file: T.Any) -> bool:  #246 (line in Coconut source)
    """Whether a pipe has input that's already been read into its buffers, which select can't see."""  #247 (line in Coconut source)
    if not (hasattr)(_os, "set_blocking"):  #248 (line in Coconut source)
        # (there isn't a way to tell on Windows before Python 3.12)
        return False  #250 (line in Coconut source)
    _os.set_blocking(file.fileno(), False)  #251 (line in Coconut source)
    try:  #252 (line in Coconut source)
        return bool(_peek_char(file))  #253 (line in Coconut source)
    except OSError:  #254 (line in Coconut source)
        # (what reading an empty pipe is on Windows)
        return False  #256 (line in Coconut source)
    finally:  #257 (line in Coconut source)
        _os.set_blocking(file.fileno(), True)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_probe)  #246 (line in Coconut source)


def _wait_for_input(handle: T.Any, timeout: _coconut.typing.Optional[float]) -> bool:  #261 (line in Coconut source)
    file = _file(handle, "hWaitForInput")  #262 (line in Coconut source)
    if (  #263 (line in Coconut source)
        not _can_seek(file)  #264 (line in Coconut source)
        and not _ahead.get(file)  #265 (line in Coconut source)
        and not can_read(file.fileno(), 0)  #266 (line in Coconut source)
        and not _probe(file)  #267 (line in Coconut source)
        and not can_read(file.fileno(), timeout)):  #268 (line in Coconut source)
        return False  #270 (line in Coconut source)
    if _is_eof(file):  #271 (line in Coconut source)
        _throw_eof("hWaitForInput", handle)  #272 (line in Coconut source)
    return True  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_input)  #261 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def hWaitForInput(handle: T.Any, millis: int) -> IO[bool]:  #276 (line in Coconut source)
    """
    hWaitForInput :: Handle -> Int -> IO Bool
    -- waits up to millis milliseconds (or forever, if it's negative) for
    --  input, and returns whether there is any; raises an EOF error at the
    --  end of the input
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _wait_for_input(handle, None if millis < 0 else millis / 1000))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hWaitForInput)  #276 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def hReady(handle: T.Any) -> IO[bool]:  #286 (line in Coconut source)
    """
    hReady :: Handle -> IO Bool
    -- whether there's input that can be read without waiting
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(hWaitForInput)(handle, 0)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hReady)  #286 (line in Coconut source)


readFile_ = readFile  #294 (line in Coconut source)


# Writing:


@_coconut_tco  #300 (line in Coconut source)
def hPutStr(handle: T.Any, s: str) -> IO[Unit]:  #300 (line in Coconut source)
    """
    hPutStr :: Handle -> String -> IO ()
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(handle, s, "hPutStr"))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStr)  #300 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def hPutStrLn(handle: T.Any, s: str) -> IO[Unit]:  #307 (line in Coconut source)
    """
    hPutStrLn :: Handle -> String -> IO ()
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(handle, s + "\n")  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStrLn)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def hPutChar(handle: T.Any, c: str) -> IO[Unit]:  #314 (line in Coconut source)
    """
    hPutChar :: Handle -> Char -> IO ()
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(handle, c)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutChar)  #314 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def hPrint(handle: T.Any, x: T.Any) -> IO[Unit]:  #321 (line in Coconut source)
    """
    hPrint :: Show a => Handle -> a -> IO ()
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(hPutStrLn)(handle, show(x))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPrint)  #321 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def hFlush(handle: T.Any) -> IO[Unit]:  #328 (line in Coconut source)
    """
    hFlush :: Handle -> IO ()
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hFlush").flush() or ())  #332 (line in Coconut source)


# Buffering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hFlush)  #328 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def hSetBuffering(handle: T.Any, mode: BufferMode) -> IO[Unit]:  #338 (line in Coconut source)
    """
    hSetBuffering :: Handle -> BufferMode -> IO ()
    -- changes when what's written to a text handle reaches the file: at
    --  once, at the end of each line, or when the buffer fills up (Python
    --  chooses its size). Binary handles keep the buffering they have
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_buffering(_file(handle, "hSetBuffering"), mode))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetBuffering)  #338 (line in Coconut source)


def _set_buffering(file: T.Any, mode: BufferMode) -> Unit:  #348 (line in Coconut source)
    if (hasattr)(file, "reconfigure"):  #349 (line in Coconut source)
        file.reconfigure(  #350 (line in Coconut source)
            line_buffering=(_coconut.isinstance)(mode, LineBuffering),  #351 (line in Coconut source)
            write_through=(_coconut.isinstance)(mode, NoBuffering))  #352 (line in Coconut source)
    file.flush()  #354 (line in Coconut source)
    return ()  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_buffering)  #348 (line in Coconut source)


if TYPE_CHECKING:  #358 (line in Coconut source)
    def _get_buffering(file: T.Any) -> BufferMode:  #358 (line in Coconut source)

        _coconut_case_file_7 = file  #360 (line in Coconut source)
        if getattr(_coconut_case_file_7, "write_through", False):  #360 (line in Coconut source)
            return NoBuffering()  #360 (line in Coconut source)
        _coconut_case_file_8 = _coconut_sentinel  #361 (line in Coconut source)
        if getattr(_coconut_case_file_8, "line_buffering", False):  #361 (line in Coconut source)
            return LineBuffering()  #361 (line in Coconut source)
        return BlockBuffering(nothing)  #362 (line in Coconut source)


else:  #358 (line in Coconut source)
    @_coconut_match_params('0 file', {"file": 'T.Any', "return": 'BufferMode'})  #358 (line in Coconut source)
    def _get_buffering(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #358 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #358 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #358 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #358 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #358 (line in Coconut source)
        if not _coconut_match_check_3:  #360 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #360 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #360 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_15  #360 (line in Coconut source)
                if not _coconut_match_kwargs:  #360 (line in Coconut source)
                    _coconut_match_check_3 = True  #360 (line in Coconut source)
            if _coconut_match_check_3:  #360 (line in Coconut source)
                file = _coconut_match_set_name_file  #360 (line in Coconut source)
                if getattr(file, "write_through", False):  #360 (line in Coconut source)

                    return NoBuffering()  #360 (line in Coconut source)
                else:  #360 (line in Coconut source)
                    _coconut_match_check_3 = False  #360 (line in Coconut source)

        if not _coconut_match_check_3:  #361 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #361 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #361 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #361 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_temp_16  #361 (line in Coconut source)
                if not _coconut_match_kwargs:  #361 (line in Coconut source)
                    _coconut_match_check_3 = True  #361 (line in Coconut source)
            if _coconut_match_check_3:  #361 (line in Coconut source)
                file = _coconut_match_set_name_file  #361 (line in Coconut source)
                if getattr(file, "line_buffering", False):  #361 (line in Coconut source)

                    return LineBuffering()  #361 (line in Coconut source)
                else:  #361 (line in Coconut source)
                    _coconut_match_check_3 = False  #361 (line in Coconut source)

        if not _coconut_match_check_3:  #362 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #362 (line in Coconut source)
            if _coconut_match_args_len == 1:  #362 (line in Coconut source)
                if not _coconut_match_kwargs:  #362 (line in Coconut source)
                    _coconut_match_check_3 = True  #362 (line in Coconut source)
            if _coconut_match_check_3:  #362 (line in Coconut source)

                return BlockBuffering(nothing)  #362 (line in Coconut source)



        if _coconut_match_check_3 is False:  #358 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_buffering', _coconut_match_args, _coconut_match_kwargs)  #358 (line in Coconut source)




@_coconut_tco  #365 (line in Coconut source)
def hGetBuffering(handle: T.Any) -> IO[BufferMode]:  #365 (line in Coconut source)
    """
    hGetBuffering :: Handle -> IO BufferMode
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_buffering(_file(handle, "hGetBuffering")))  #369 (line in Coconut source)


# Seeking and file sizes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetBuffering)  #365 (line in Coconut source)


class _coconut_union_SeekMode(_coconut.union_base):  #375 (line in Coconut source)
    """
    data SeekMode = AbsoluteSeek | RelativeSeek | SeekFromEnd
    """  #378 (line in Coconut source)
    __slots__ = ()  #375 (line in Coconut source)
    if TYPE_CHECKING:  #375 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AbsoluteSeek], _coconut.typing.Type[RelativeSeek], _coconut.typing.Type[SeekFromEnd]], ...]]'  #375 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SeekMode]]'  #375 (line in Coconut source)
    else:  #375 (line in Coconut source)
        _coconut_union_variants = ('AbsoluteSeek', 'RelativeSeek', 'SeekFromEnd')  #375 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SeekMode = _coconut.class_named(_coconut_py_str('SeekMode'))(_coconut_union_SeekMode)  #375 (line in Coconut source)
class AbsoluteSeek(_coconut_union_SeekMode, _coconut.collections.namedtuple("AbsoluteSeek", ()), _coconut.union_variant):  #379 (line in Coconut source)
    __slots__ = ()  #379 (line in Coconut source)
    _coconut_is_data = True  #379 (line in Coconut source)
    __match_args__ = ()  #379 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #379 (line in Coconut source)
    def __eq__(self, other):  #379 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #379 (line in Coconut source)
    def __hash__(self):  #379 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #379 (line in Coconut source)
    if not TYPE_CHECKING:  #379 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #379 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #379 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #379 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #379 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #379 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #379 (line in Coconut source)

class RelativeSeek(_coconut_union_SeekMode, _coconut.collections.namedtuple("RelativeSeek", ()), _coconut.union_variant):  #380 (line in Coconut source)
    __slots__ = ()  #380 (line in Coconut source)
    _coconut_is_data = True  #380 (line in Coconut source)
    __match_args__ = ()  #380 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #380 (line in Coconut source)
    def __eq__(self, other):  #380 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #380 (line in Coconut source)
    def __hash__(self):  #380 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #380 (line in Coconut source)
    if not TYPE_CHECKING:  #380 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #380 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #380 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #380 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #380 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #380 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #380 (line in Coconut source)

class SeekFromEnd(_coconut_union_SeekMode, _coconut.collections.namedtuple("SeekFromEnd", ()), _coconut.union_variant):  #381 (line in Coconut source)
    __slots__ = ()  #381 (line in Coconut source)
    _coconut_is_data = True  #381 (line in Coconut source)
    __match_args__ = ()  #381 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #381 (line in Coconut source)
    def __eq__(self, other):  #381 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #381 (line in Coconut source)
    def __hash__(self):  #381 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #381 (line in Coconut source)
    if not TYPE_CHECKING:  #381 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #381 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #381 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #381 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #381 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #381 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #381 (line in Coconut source)



if TYPE_CHECKING:  #375 (line in Coconut source)
    SeekMode: _coconut.typing.TypeAlias = AbsoluteSeek | RelativeSeek | SeekFromEnd  #375 (line in Coconut source)
else:  #375 (line in Coconut source)
    _coconut_union_SeekMode.__union_variants__ = (AbsoluteSeek, RelativeSeek, SeekFromEnd)  #375 (line in Coconut source)
    _coconut_union_SeekMode.__union__ = _coconut_union_SeekMode  #375 (line in Coconut source)
    SeekMode = _coconut_union_SeekMode  #375 (line in Coconut source)

@_coconut_tco  #384 (line in Coconut source)
def hTell(handle: T.Any) -> IO[int]:  #384 (line in Coconut source)
    """
    hTell :: Handle -> IO Integer
    -- the position in the file, in bytes for a binary handle; for a text
    --  handle, what it's for is to be given back to hSeek
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hTell").tell())  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hTell)  #384 (line in Coconut source)


def _end_of(file: T.Any) -> int:  #393 (line in Coconut source)
    """The position of the end of file, leaving file where it was."""  #394 (line in Coconut source)
    pos = file.tell()  #395 (line in Coconut source)
    end = file.seek(0, _os.SEEK_END)  #396 (line in Coconut source)
    file.seek(pos)  #397 (line in Coconut source)
    return end  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end_of)  #393 (line in Coconut source)


if TYPE_CHECKING:  #401 (line in Coconut source)
    def _seek_target(file: T.Any, mode: SeekMode, offset: int) -> int:  #401 (line in Coconut source)
        """The absolute position to seek to (Python only seeks relatively in binary files)."""  #401 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #401 (line in Coconut source)
            if _coconut.isinstance(mode, AbsoluteSeek) or _coconut.isinstance(mode, RelativeSeek) or _coconut.isinstance(mode, SeekFromEnd):  #401 (line in Coconut source)
                pass  #401 (line in Coconut source)
            else:  #401 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #401 (line in Coconut source)
        if _coconut.isinstance(mode, AbsoluteSeek):  #404 (line in Coconut source)
            return offset  #404 (line in Coconut source)
        if _coconut.isinstance(mode, RelativeSeek):  #405 (line in Coconut source)
            return file.tell() + offset  #405 (line in Coconut source)
        if _coconut.isinstance(mode, SeekFromEnd):  #406 (line in Coconut source)
            return _end_of(file) + offset  #406 (line in Coconut source)


        raise _coconut.NotImplementedError  #401 (line in Coconut source)
else:  #401 (line in Coconut source)
    @_coconut_match_params('2 file, mode, offset', {"file": 'T.Any', "mode": 'SeekMode', "offset": 'int', "return": 'int'})  #401 (line in Coconut source)
    def _seek_target(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #401 (line in Coconut source)
        """The absolute position to seek to (Python only seeks relatively in binary files)."""  #401 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #401 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #401 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #401 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #401 (line in Coconut source)
        if not _coconut_match_check_4:  #404 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #404 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("offset" in _coconut_match_kwargs)):  #404 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #404 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("offset")  #404 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, AbsoluteSeek):  #404 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is AbsoluteSeek and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, AbsoluteSeek, 'AbsoluteSeek', 0)  #404 (line in Coconut source)
                    _coconut_match_set_name_offset = _coconut_match_temp_18  #404 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #404 (line in Coconut source)
                        if not _coconut_match_kwargs:  #404 (line in Coconut source)
                            _coconut_match_check_4 = True  #404 (line in Coconut source)
            if _coconut_match_check_4:  #404 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #404 (line in Coconut source)

                return offset  #404 (line in Coconut source)

        if not _coconut_match_check_4:  #405 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #405 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("file" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("offset" in _coconut_match_kwargs)):  #405 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_args[0]  #405 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #405 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("offset")  #405 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, RelativeSeek):  #405 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is RelativeSeek and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, RelativeSeek, 'RelativeSeek', 0)  #405 (line in Coconut source)
                    _coconut_match_set_name_offset = _coconut_match_temp_21  #405 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #405 (line in Coconut source)
                        if not _coconut_match_kwargs:  #405 (line in Coconut source)
                            _coconut_match_check_4 = True  #405 (line in Coconut source)
            if _coconut_match_check_4:  #405 (line in Coconut source)
                file = _coconut_match_set_name_file  #405 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #405 (line in Coconut source)

                return file.tell() + offset  #405 (line in Coconut source)

        if not _coconut_match_check_4:  #406 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #406 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("file" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("offset" in _coconut_match_kwargs)):  #406 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_args[0]  #406 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #406 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("offset")  #406 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, SeekFromEnd):  #406 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is SeekFromEnd and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, SeekFromEnd, 'SeekFromEnd', 0)  #406 (line in Coconut source)
                    _coconut_match_set_name_offset = _coconut_match_temp_24  #406 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #406 (line in Coconut source)
                        if not _coconut_match_kwargs:  #406 (line in Coconut source)
                            _coconut_match_check_4 = True  #406 (line in Coconut source)
            if _coconut_match_check_4:  #406 (line in Coconut source)
                file = _coconut_match_set_name_file  #406 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #406 (line in Coconut source)

                return _end_of(file) + offset  #406 (line in Coconut source)



        if _coconut_match_check_4 is False:  #401 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _seek_target', _coconut_match_args, _coconut_match_kwargs)  #401 (line in Coconut source)




def _seek(handle: T.Any, mode: SeekMode, offset: int) -> Unit:  #409 (line in Coconut source)
    file = _file(handle, "hSeek")  #410 (line in Coconut source)
    target = _seek_target(file, mode, offset)  #411 (line in Coconut source)
    if target < 0:  #412 (line in Coconut source)
        raise _io_error(InvalidArgument(), "hSeek", "negative position", handle)  #413 (line in Coconut source)
    file.seek(target)  #414 (line in Coconut source)
    return ()  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seek)  #409 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def hSeek(handle: T.Any, mode: SeekMode, offset: int) -> IO[Unit]:  #418 (line in Coconut source)
    """
    hSeek :: Handle -> SeekMode -> Integer -> IO ()
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _seek(handle, mode, offset))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSeek)  #418 (line in Coconut source)


class HandlePosn(_coconut.NamedTuple("HandlePosn", [("handle", 'T.Any'), ("position", 'int')])):  #425 (line in Coconut source)
    """
    data HandlePosn
    -- a position in a file, from hGetPosn, that hSetPosn returns to
    """  #429 (line in Coconut source)
    __slots__ = ()  #425 (line in Coconut source)
    _coconut_is_data = True  #425 (line in Coconut source)
    __match_args__ = ('handle', 'position')  #425 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #425 (line in Coconut source)
    def __eq__(self, other):  #425 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #425 (line in Coconut source)
    def __hash__(self):  #425 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #425 (line in Coconut source)
    if not TYPE_CHECKING:  #425 (line in Coconut source)
        handle: T.Any  #425 (line in Coconut source)
        position: int  #425 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #425 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #425 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #425 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #425 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #425 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handle, position,) = _coconut.data_field_getters(2)  #425 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #425 (line in Coconut source)

    def __show__(self) -> str:  #430 (line in Coconut source)
        return f"{self.handle!r} at position {self.position}"  #430 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handle', 'position'))  #430 (line in Coconut source)

@_coconut_tco  #433 (line in Coconut source)
def hGetPosn(handle: T.Any) -> IO[HandlePosn]:  #433 (line in Coconut source)
    """
    hGetPosn :: Handle -> IO HandlePosn
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: HandlePosn(handle, _file(handle, "hGetPosn").tell()))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetPosn)  #433 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def hSetPosn(posn: HandlePosn) -> IO[Unit]:  #440 (line in Coconut source)
    """
    hSetPosn :: HandlePosn -> IO ()
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(hSeek)(posn.handle, AbsoluteSeek(), posn.position)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetPosn)  #440 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def _file_size(file: T.Any) -> int:  #447 (line in Coconut source)
    file.flush()  #448 (line in Coconut source)
    return _coconut_tail_call_of(_end_of)(file)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_size)  #447 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def hFileSize(handle: T.Any) -> IO[int]:  #452 (line in Coconut source)
    """
    hFileSize :: Handle -> IO Integer
    -- in bytes
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file_size(_file(handle, "hFileSize")))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hFileSize)  #452 (line in Coconut source)


def _set_file_size(file: T.Any, size: int) -> Unit:  #460 (line in Coconut source)
    file.flush()  #461 (line in Coconut source)
    file.truncate(size)  #462 (line in Coconut source)
    return ()  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_file_size)  #460 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def hSetFileSize(handle: T.Any, size: int) -> IO[Unit]:  #466 (line in Coconut source)
    """
    hSetFileSize :: Handle -> Integer -> IO ()
    -- truncates the file, or extends it with zero bytes
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_file_size(_file(handle, "hSetFileSize"), size))  #471 (line in Coconut source)


# Properties of handles:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetFileSize)  #466 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def _closed(handle: T.Any) -> bool:  #477 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(handle, "closed", False)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #477 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def hIsOpen(handle: T.Any) -> IO[bool]:  #480 (line in Coconut source)
    """
    hIsOpen :: Handle -> IO Bool
    """  #483 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: not _closed(handle))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsOpen)  #480 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def hIsClosed(handle: T.Any) -> IO[bool]:  #487 (line in Coconut source)
    """
    hIsClosed :: Handle -> IO Bool
    """  #490 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _closed(handle))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsClosed)  #487 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def hIsReadable(handle: T.Any) -> IO[bool]:  #494 (line in Coconut source)
    """
    hIsReadable :: Handle -> IO Bool
    """  #497 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsReadable").readable())  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsReadable)  #494 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def hIsWritable(handle: T.Any) -> IO[bool]:  #501 (line in Coconut source)
    """
    hIsWritable :: Handle -> IO Bool
    """  #504 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsWritable").writable())  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsWritable)  #501 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def hIsSeekable(handle: T.Any) -> IO[bool]:  #508 (line in Coconut source)
    """
    hIsSeekable :: Handle -> IO Bool
    """  #511 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _can_seek(_file(handle, "hIsSeekable")))  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsSeekable)  #508 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def hIsTerminalDevice(handle: T.Any) -> IO[bool]:  #515 (line in Coconut source)
    """
    hIsTerminalDevice :: Handle -> IO Bool
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file(handle, "hIsTerminalDevice").isatty())  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsTerminalDevice)  #515 (line in Coconut source)


if TYPE_CHECKING:  #522 (line in Coconut source)
    def _show_buffering(mode: BufferMode) -> str:  #522 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #522 (line in Coconut source)
            if _coconut.isinstance(mode, NoBuffering) or _coconut.isinstance(mode, LineBuffering) or _coconut.isinstance(mode, BlockBuffering):  #522 (line in Coconut source)
                pass  #522 (line in Coconut source)
            else:  #522 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #522 (line in Coconut source)
        if _coconut.isinstance(mode, NoBuffering):  #524 (line in Coconut source)
            return "none"  #524 (line in Coconut source)
        if _coconut.isinstance(mode, LineBuffering):  #525 (line in Coconut source)
            return "line"  #525 (line in Coconut source)
        if _coconut.isinstance(mode, BlockBuffering):  #526 (line in Coconut source)
            return "block (default)"  #526 (line in Coconut source)


        raise _coconut.NotImplementedError  #522 (line in Coconut source)
else:  #522 (line in Coconut source)
    @_coconut_match_params('1 mode', {"mode": 'BufferMode', "return": 'str'})  #522 (line in Coconut source)
    def _show_buffering(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #522 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #522 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #522 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #522 (line in Coconut source)
        if not _coconut_match_check_5:  #524 (line in Coconut source)
            if _coconut_match_args_len == 1:  #524 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #524 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, NoBuffering):  #524 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is NoBuffering and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, NoBuffering, 'NoBuffering', 0)  #524 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #524 (line in Coconut source)
                        if not _coconut_match_kwargs:  #524 (line in Coconut source)
                            _coconut_match_check_5 = True  #524 (line in Coconut source)
            if _coconut_match_check_5:  #524 (line in Coconut source)

                return "none"  #524 (line in Coconut source)

        if not _coconut_match_check_5:  #525 (line in Coconut source)
            if _coconut_match_args_len == 1:  #525 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #525 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, LineBuffering):  #525 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is LineBuffering and _coconut.len(_coconut_match_temp_28) == 0 else _coconut_match_data_fields(_coconut_match_temp_28, LineBuffering, 'LineBuffering', 0)  #525 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #525 (line in Coconut source)
                        if not _coconut_match_kwargs:  #525 (line in Coconut source)
                            _coconut_match_check_5 = True  #525 (line in Coconut source)
            if _coconut_match_check_5:  #525 (line in Coconut source)

                return "line"  #525 (line in Coconut source)

        if not _coconut_match_check_5:  #526 (line in Coconut source)
            if _coconut_match_args_len == 1:  #526 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #526 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, BlockBuffering):  #526 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is BlockBuffering and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, BlockBuffering, 'BlockBuffering', 1)  #526 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #526 (line in Coconut source)
                        if not _coconut_match_kwargs:  #526 (line in Coconut source)
                            _coconut_match_check_5 = True  #526 (line in Coconut source)
            if _coconut_match_check_5:  #526 (line in Coconut source)

                return "block (default)"  #526 (line in Coconut source)



        if _coconut_match_check_5 is False:  #522 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_buffering', _coconut_match_args, _coconut_match_kwargs)  #522 (line in Coconut source)




if TYPE_CHECKING:  #529 (line in Coconut source)
    def _show_handle(handle: T.Any) -> str:  #529 (line in Coconut source)

        _coconut_case_item_0 = handle  #531 (line in Coconut source)
        if _coconut.bool():  #531 (line in Coconut source)
            _coconut_case_handle_0 = _coconut_sentinel  #531 (line in Coconut source)
            return f"{{loc={_location(_coconut_case_handle_0)},type=closed}}"  #531 (line in Coconut source)
        _coconut_case_handle_1 = _coconut_sentinel  #532 (line in Coconut source)
        _coconut_where_access_0 = " and ".join(  #534 (line in Coconut source)
            [kind for kind in ("readable", "writable") if getattr(_coconut_case_handle_1, kind)()])  #535 (line in Coconut source)


        return f"{{loc={_location(_coconut_case_handle_1)},type={_coconut_where_access_0},buffering={_show_buffering(_get_buffering(_coconut_case_handle_1))}}}"  #533 (line in Coconut source)

else:  #529 (line in Coconut source)
    @_coconut_match_params('0 handle', {"handle": 'T.Any', "return": 'str'})  #529 (line in Coconut source)
    def _show_handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #529 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #529 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #529 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #529 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #529 (line in Coconut source)
        if not _coconut_match_check_6:  #531 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #531 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)):  #531 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #531 (line in Coconut source)
                if (_closed)(_coconut_match_temp_32):  #531 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_temp_32  #531 (line in Coconut source)
                    if not _coconut_match_kwargs:  #531 (line in Coconut source)
                        _coconut_match_check_6 = True  #531 (line in Coconut source)
            if _coconut_match_check_6:  #531 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #531 (line in Coconut source)

                return f"{{loc={_location(handle)},type=closed}}"  #531 (line in Coconut source)

        if not _coconut_match_check_6:  #532 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #532 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)):  #532 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #532 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_temp_33  #532 (line in Coconut source)
                if not _coconut_match_kwargs:  #532 (line in Coconut source)
                    _coconut_match_check_6 = True  #532 (line in Coconut source)
            if _coconut_match_check_6:  #532 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #532 (line in Coconut source)

                _coconut_where_access_0 = " and ".join(  #534 (line in Coconut source)
                    [kind for kind in ("readable", "writable") if getattr(handle, kind)()])  #535 (line in Coconut source)


                return f"{{loc={_location(handle)},type={_coconut_where_access_0},buffering={_show_buffering(_get_buffering(handle))}}}"  #533 (line in Coconut source)


        if _coconut_match_check_6 is False:  #529 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_handle', _coconut_match_args, _coconut_match_kwargs)  #529 (line in Coconut source)




def _location(handle: T.Any) -> str:  #539 (line in Coconut source)
    return (repr(handle)  #540 (line in Coconut source)
        if (isinstance)(handle, _StdHandle)  #541 (line in Coconut source)
        else str(getattr(handle, "name", handle)))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_location)  #539 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def hShow(handle: T.Any) -> IO[str]:  #546 (line in Coconut source)
    """
    hShow :: Handle -> IO String
    -- describes the handle's current state, for debugging
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _show_handle(handle))  #551 (line in Coconut source)


# Text encodings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hShow)  #546 (line in Coconut source)


class TextEncoding(_coconut.NamedTuple("TextEncoding", [("textEncodingName", 'str'), ("codec", 'str'), ("errors", 'str')])):  #557 (line in Coconut source)
    """
    data TextEncoding
    -- how a text handle's characters are stored as bytes: a name, the
    --  Python codec it stands for, and what to do with characters that it
    --  can't encode or decode
    """  #563 (line in Coconut source)
    __slots__ = ()  #557 (line in Coconut source)
    _coconut_is_data = True  #557 (line in Coconut source)
    __match_args__ = ('textEncodingName', 'codec', 'errors')  #557 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #557 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #557 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #557 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #557 (line in Coconut source)
    def __eq__(self, other):  #557 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #557 (line in Coconut source)
    def __hash__(self):  #557 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #557 (line in Coconut source)
    if not TYPE_CHECKING:  #557 (line in Coconut source)
        textEncodingName: str  #557 (line in Coconut source)
        codec: str  #557 (line in Coconut source)
        errors: str  #557 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #557 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #557 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #557 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #557 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #557 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (textEncodingName, codec, errors,) = _coconut.data_field_getters(3)  #557 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #557 (line in Coconut source)
    def __new__(cls, textEncodingName: str, codec: str, errors: str="strict"):  #557 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (textEncodingName, codec, errors))  #557 (line in Coconut source)
    if not TYPE_CHECKING:  #557 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #557 (line in Coconut source)
        _field_defaults = {"errors": __new__.__defaults__[0]}  #557 (line in Coconut source)

    def __show__(self) -> str:  #564 (line in Coconut source)
        return self.textEncodingName  #564 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('textEncodingName', 'codec', 'errors'))  #564 (line in Coconut source)

latin1 = TextEncoding("ISO-8859-1", "latin-1")  #567 (line in Coconut source)
utf8 = TextEncoding("UTF-8", "utf-8")  #568 (line in Coconut source)
utf8_bom = TextEncoding("UTF-8BOM", "utf-8-sig")  #569 (line in Coconut source)
utf16 = TextEncoding("UTF-16", "utf-16")  #570 (line in Coconut source)
utf16le = TextEncoding("UTF-16LE", "utf-16-le")  #571 (line in Coconut source)
utf16be = TextEncoding("UTF-16BE", "utf-16-be")  #572 (line in Coconut source)
utf32 = TextEncoding("UTF-32", "utf-32")  #573 (line in Coconut source)
utf32le = TextEncoding("UTF-32LE", "utf-32-le")  #574 (line in Coconut source)
utf32be = TextEncoding("UTF-32BE", "utf-32-be")  #575 (line in Coconut source)
#: -- each character is one byte
char8 = TextEncoding("binary", "latin-1")  #577 (line in Coconut source)
#: -- the encoding that openFile and readFile use
localeEncoding = (lambda codec: TextEncoding(codec, codec))(  #579 (line in Coconut source)
    _locale.getpreferredencoding(False))  #580 (line in Coconut source)

#: GHC's suffixes for encoding names, as Python's error handlers
_error_suffixes: T.Dict[str, str] = {  #584 (line in Coconut source)
    "": "strict",  #585 (line in Coconut source)
    "IGNORE": "ignore",  #586 (line in Coconut source)
    "TRANSLIT": "replace",  #587 (line in Coconut source)
    "ROUNDTRIP": "surrogateescape"}  #588 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #584 (line in Coconut source)


def _make_encoding(name: str) -> TextEncoding:  #592 (line in Coconut source)
    codec, _, suffix = name.partition("//")  #593 (line in Coconut source)
    if suffix not in _error_suffixes or safe_call("".encode, codec).error is not None:  #594 (line in Coconut source)
        raise _io_error(InvalidArgument(), "mkTextEncoding", f"unknown encoding: {name}")  #595 (line in Coconut source)
    return TextEncoding(name, codec, _error_suffixes[suffix])  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_encoding)  #592 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def mkTextEncoding(name: str) -> IO[TextEncoding]:  #599 (line in Coconut source)
    """
    mkTextEncoding :: String -> IO TextEncoding
    -- the encoding called name, which can end in //IGNORE (to skip invalid
    --  characters), //TRANSLIT (to replace them), or //ROUNDTRIP
    """  #604 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _make_encoding(name))  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkTextEncoding)  #599 (line in Coconut source)


if TYPE_CHECKING:  #608 (line in Coconut source)
    def _reconfigure(handle: T.Any, location: str, **options: T.Any) -> Unit:  #608 (line in Coconut source)
        """Changes how a text handle translates text (which Python doesn't allow after reading from it)."""  #608 (line in Coconut source)

        _coconut_case_handle_2 = handle  #611 (line in Coconut source)
        if not (hasattr)(_file(_coconut_case_handle_2, location), "reconfigure"):  #611 (line in Coconut source)
            raise _io_error(  #612 (line in Coconut source)
                UnsupportedOperation(), location, "not a text file handle", _coconut_case_handle_2)  #613 (line in Coconut source)
        return ((() if  #615 (line in Coconut source)
            (__coconut_none_coalesce_0__ := _file(handle, location).reconfigure(**options)) is None else __coconut_none_coalesce_0__))  #616 (line in Coconut source)


else:  #608 (line in Coconut source)
    @_coconut_match_params('0 handle, location, **options', {"handle": 'T.Any', "location": 'str', "options": 'T.Any', "return": 'Unit'})  #608 (line in Coconut source)
    def _reconfigure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #608 (line in Coconut source)
        """Changes how a text handle translates text (which Python doesn't allow after reading from it)."""  #608 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #608 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #608 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #608 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #608 (line in Coconut source)
        if not _coconut_match_check_7:  #611 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #611 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("location" in _coconut_match_kwargs)):  #611 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #611 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("location")  #611 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_temp_34  #611 (line in Coconut source)
                _coconut_match_set_name_location = _coconut_match_temp_35  #611 (line in Coconut source)
                _coconut_match_check_7 = True  #611 (line in Coconut source)
            if _coconut_match_check_7:  #611 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #611 (line in Coconut source)
                location = _coconut_match_set_name_location  #611 (line in Coconut source)
                if not (hasattr)(_file(handle, location), "reconfigure"):  #611 (line in Coconut source)

                    raise _io_error(  #612 (line in Coconut source)
                        UnsupportedOperation(), location, "not a text file handle", handle)  #613 (line in Coconut source)
                else:  #611 (line in Coconut source)
                    _coconut_match_check_7 = False  #611 (line in Coconut source)

        if not _coconut_match_check_7:  #615 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #615 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("location" in _coconut_match_kwargs)):  #615 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #615 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("location")  #615 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_temp_36  #615 (line in Coconut source)
                _coconut_match_set_name_location = _coconut_match_temp_37  #615 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_kwargs  #615 (line in Coconut source)
                _coconut_match_check_7 = True  #615 (line in Coconut source)
            if _coconut_match_check_7:  #615 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #615 (line in Coconut source)
                location = _coconut_match_set_name_location  #615 (line in Coconut source)
                options = _coconut_match_set_name_options  #615 (line in Coconut source)

                return ((() if (__coconut_none_coalesce_0__ := _file(handle, location).reconfigure(**options)) is None else __coconut_none_coalesce_0__))  #616 (line in Coconut source)



        if _coconut_match_check_7 is False:  #608 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reconfigure', _coconut_match_args)  #608 (line in Coconut source)




@_coconut_tco  #620 (line in Coconut source)
def hSetEncoding(handle: T.Any, encoding: TextEncoding) -> IO[Unit]:  #620 (line in Coconut source)
    """
    hSetEncoding :: Handle -> TextEncoding -> IO ()
    -- (Python only allows this before anything is read from the handle)
    """  #624 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #625 (line in Coconut source)
        lambda: _reconfigure(  #626 (line in Coconut source)
            handle, "hSetEncoding", encoding=encoding.codec, errors=encoding.errors))  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetEncoding)  #620 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def _get_encoding(file: T.Any) -> Maybe[TextEncoding]:  #632 (line in Coconut source)
    codec = getattr(file, "encoding", None)  #633 (line in Coconut source)
    if codec is None:  #636 (line in Coconut source)
        return nothing  #635 (line in Coconut source)
    return _coconut_tail_call_of(Just)(TextEncoding(codec, codec, file.errors or "strict"))  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_encoding)  #632 (line in Coconut source)


@_coconut_tco  #641 (line in Coconut source)
def hGetEncoding(handle: T.Any) -> IO[Maybe[TextEncoding]]:  #641 (line in Coconut source)
    """
    hGetEncoding :: Handle -> IO (Maybe TextEncoding)
    -- Nothing for a binary handle
    """  #645 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_encoding(_file(handle, "hGetEncoding")))  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetEncoding)  #641 (line in Coconut source)


@_coconut_tco  #649 (line in Coconut source)
def hSetBinaryMode(handle: T.Any, binary: bool) -> IO[Unit]:  #649 (line in Coconut source)
    """
    hSetBinaryMode :: Handle -> Bool -> IO ()
    -- in binary mode, a text handle's characters are its bytes, and
    --  newlines aren't translated
    """  #654 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (  #655 (line in Coconut source)
        _reconfigure(  #656 (line in Coconut source)
            handle, "hSetBinaryMode", encoding=char8.codec, errors="strict", newline="")  #657 (line in Coconut source)
        if binary  #659 (line in Coconut source)
        else _reconfigure(  #660 (line in Coconut source)
            handle,  #661 (line in Coconut source)
            "hSetBinaryMode",  #662 (line in Coconut source)
            encoding=localeEncoding.codec,  #663 (line in Coconut source)
            errors="strict",  #664 (line in Coconut source)
            newline=None)))  #665 (line in Coconut source)


# Newlines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetBinaryMode)  #649 (line in Coconut source)


class _coconut_union_Newline(_coconut.union_base):  #673 (line in Coconut source)
    """
    data Newline = LF | CRLF
    """  #676 (line in Coconut source)
    __slots__ = ()  #673 (line in Coconut source)
    if TYPE_CHECKING:  #673 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LF], _coconut.typing.Type[CRLF]], ...]]'  #673 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Newline]]'  #673 (line in Coconut source)
    else:  #673 (line in Coconut source)
        _coconut_union_variants = ('LF', 'CRLF')  #673 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Newline = _coconut.class_named(_coconut_py_str('Newline'))(_coconut_union_Newline)  #673 (line in Coconut source)
class LF(_coconut_union_Newline, _coconut.collections.namedtuple("LF", ()), _coconut.union_variant):  #677 (line in Coconut source)
    __slots__ = ()  #677 (line in Coconut source)
    _coconut_is_data = True  #677 (line in Coconut source)
    __match_args__ = ()  #677 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #677 (line in Coconut source)
    def __eq__(self, other):  #677 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #677 (line in Coconut source)
    def __hash__(self):  #677 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #677 (line in Coconut source)
    if not TYPE_CHECKING:  #677 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #677 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #677 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #677 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #677 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #677 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #677 (line in Coconut source)

class CRLF(_coconut_union_Newline, _coconut.collections.namedtuple("CRLF", ()), _coconut.union_variant):  #678 (line in Coconut source)
    __slots__ = ()  #678 (line in Coconut source)
    _coconut_is_data = True  #678 (line in Coconut source)
    __match_args__ = ()  #678 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #678 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #678 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #678 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #678 (line in Coconut source)
    def __eq__(self, other):  #678 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #678 (line in Coconut source)
    def __hash__(self):  #678 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #678 (line in Coconut source)
    if not TYPE_CHECKING:  #678 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #678 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #678 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #678 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #678 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #678 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #678 (line in Coconut source)



if TYPE_CHECKING:  #673 (line in Coconut source)
    Newline: _coconut.typing.TypeAlias = LF | CRLF  #673 (line in Coconut source)
else:  #673 (line in Coconut source)
    _coconut_union_Newline.__union_variants__ = (LF, CRLF)  #673 (line in Coconut source)
    _coconut_union_Newline.__union__ = _coconut_union_Newline  #673 (line in Coconut source)
    Newline = _coconut_union_Newline  #673 (line in Coconut source)

class NewlineMode(_coconut.NamedTuple("NewlineMode", [("inputNL", 'Newline'), ("outputNL", 'Newline')])):  #681 (line in Coconut source)
    """
    data NewlineMode = NewlineMode {inputNL :: Newline, outputNL :: Newline}
    -- which newlines in a file "\\n" stands for, when reading and writing
    """  #685 (line in Coconut source)


    __slots__ = ()  #681 (line in Coconut source)
    _coconut_is_data = True  #681 (line in Coconut source)
    __match_args__ = ('inputNL', 'outputNL')  #681 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #681 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #681 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #681 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #681 (line in Coconut source)
    def __eq__(self, other):  #681 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #681 (line in Coconut source)
    def __hash__(self):  #681 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #681 (line in Coconut source)
    if not TYPE_CHECKING:  #681 (line in Coconut source)
        inputNL: Newline  #681 (line in Coconut source)
        outputNL: Newline  #681 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #681 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #681 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #681 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #681 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #681 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inputNL, outputNL,) = _coconut.data_field_getters(2)  #681 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #681 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inputNL', 'outputNL'))  #681 (line in Coconut source)

nativeNewline: Newline = CRLF() if _os.linesep == "\r\n" else LF()  #688 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #688 (line in Coconut source)
universalNewlineMode = NewlineMode(CRLF(), nativeNewline)  #689 (line in Coconut source)
nativeNewlineMode = NewlineMode(nativeNewline, nativeNewline)  #690 (line in Coconut source)
noNewlineTranslation = NewlineMode(LF(), LF())  #691 (line in Coconut source)


if TYPE_CHECKING:  #694 (line in Coconut source)
    def _python_newline(mode: NewlineMode, readable: bool, writable: bool) -> _coconut.typing.Optional[str]:  #694 (line in Coconut source)
        """Python's newline argument for a mode, for reading (if readable) and writing (if writable)."""  #694 (line in Coconut source)

        if _coconut.isinstance(mode, NewlineMode) and _coconut.isinstance(mode.inputNL, LF) and _coconut.isinstance(mode.outputNL, LF) and _coconut.bool():  #697 (line in Coconut source)
            return "\n"  #697 (line in Coconut source)
        if _coconut.isinstance(mode, NewlineMode) and _coconut.isinstance(mode.inputNL, CRLF) and _coconut.bool():  #698 (line in Coconut source)
            out = mode.outputNL  #698 (line in Coconut source)
            if out == nativeNewline:  #698 (line in Coconut source)
                return None  #698 (line in Coconut source)
        if _coconut.isinstance(mode, NewlineMode) and _coconut.isinstance(mode.inputNL, LF) and _coconut.isinstance(writable, _coconut.bool) and writable is False and _coconut.bool():  #699 (line in Coconut source)
            return "\n"  #699 (line in Coconut source)
        if _coconut.isinstance(mode, NewlineMode) and _coconut.isinstance(mode.inputNL, CRLF) and _coconut.isinstance(writable, _coconut.bool) and writable is False and _coconut.bool():  #700 (line in Coconut source)
            return None  #700 (line in Coconut source)
        if _coconut.isinstance(mode, NewlineMode) and _coconut.isinstance(mode.outputNL, LF) and _coconut.isinstance(readable, _coconut.bool) and readable is False and _coconut.bool():  #701 (line in Coconut source)
            return "\n"  #701 (line in Coconut source)
        if _coconut.isinstance(mode, NewlineMode) and _coconut.isinstance(mode.outputNL, CRLF) and _coconut.isinstance(readable, _coconut.bool) and readable is False and _coconut.bool():  #702 (line in Coconut source)
            return "\r\n"  #702 (line in Coconut source)
        raise _io_error(  #704 (line in Coconut source)
            UnsupportedOperation(),  #705 (line in Coconut source)
            "hSetNewlineMode",  #706 (line in Coconut source)
            "a handle for both reading and writing has to translate both")  #707 (line in Coconut source)


else:  #694 (line in Coconut source)
    @_coconut_match_params('3 mode, readable, writable', {"mode": 'NewlineMode', "readable": 'bool', "writable": 'bool', "return": '_coconut.typing.Optional[str]'})  #694 (line in Coconut source)
    def _python_newline(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #694 (line in Coconut source)
        """Python's newline argument for a mode, for reading (if readable) and writing (if writable)."""  #694 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #694 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #694 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #694 (line in Coconut source)
        if not _coconut_match_check_8:  #697 (line in Coconut source)
            if not TYPE_CHECKING:  #697 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], NewlineMode)) if _coconut_match_args_len == 3 else False  #697 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #697 (line in Coconut source)
                if _coconut_match_args_len == 3:  #697 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #697 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_38, NewlineMode)):  #697 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is NewlineMode and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, NewlineMode, 'NewlineMode', 2)  #697 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #697 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_temp_39[0]  #697 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_39[1]  #697 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_40, LF)) and (_coconut.isinstance(_coconut_match_temp_41, LF)):  #697 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is LF and _coconut.len(_coconut_match_temp_40) == 0 else _coconut_match_data_fields(_coconut_match_temp_40, LF, 'LF', 0)  #697 (line in Coconut source)
                                _coconut_match_temp_43 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is LF and _coconut.len(_coconut_match_temp_41) == 0 else _coconut_match_data_fields(_coconut_match_temp_41, LF, 'LF', 0)  #697 (line in Coconut source)
                                if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_43 is not None):  #697 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #697 (line in Coconut source)
                                        _coconut_match_check_8 = True  #697 (line in Coconut source)
                if _coconut_match_check_8:  #697 (line in Coconut source)

                    return "\n"  #697 (line in Coconut source)

        if not _coconut_match_check_8:  #698 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #698 (line in Coconut source)
                if _coconut_match_args_len == 3:  #698 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0]  #698 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_44, NewlineMode)):  #698 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is NewlineMode and _coconut.len(_coconut_match_temp_44) == 2 else _coconut_match_data_fields(_coconut_match_temp_44, NewlineMode, 'NewlineMode', 2)  #698 (line in Coconut source)
                        if _coconut_match_temp_45 is not None:  #698 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_temp_45[0]  #698 (line in Coconut source)
                            _coconut_match_set_name_out = _coconut_match_temp_45[1]  #698 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_46, CRLF):  #698 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is CRLF and _coconut.len(_coconut_match_temp_46) == 0 else _coconut_match_data_fields(_coconut_match_temp_46, CRLF, 'CRLF', 0)  #698 (line in Coconut source)
                                if _coconut_match_temp_47 is not None:  #698 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #698 (line in Coconut source)
                                        _coconut_match_check_8 = True  #698 (line in Coconut source)
                if _coconut_match_check_8:  #698 (line in Coconut source)
                    out = _coconut_match_set_name_out  #698 (line in Coconut source)
                    if out == nativeNewline:  #698 (line in Coconut source)

                        return None  #698 (line in Coconut source)
                    else:  #698 (line in Coconut source)
                        _coconut_match_check_8 = False  #698 (line in Coconut source)

        if not _coconut_match_check_8:  #699 (line in Coconut source)
            if _coconut_match_args_len == 3:  #699 (line in Coconut source)
                if _coconut_match_args[2] is False:  #699 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0]  #699 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_48, NewlineMode):  #699 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is NewlineMode and _coconut.len(_coconut_match_temp_48) == 2 else _coconut_match_data_fields(_coconut_match_temp_48, NewlineMode, 'NewlineMode', 2)  #699 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #699 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_temp_49[0]  #699 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_50, LF):  #699 (line in Coconut source)
                                _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is LF and _coconut.len(_coconut_match_temp_50) == 0 else _coconut_match_data_fields(_coconut_match_temp_50, LF, 'LF', 0)  #699 (line in Coconut source)
                                if _coconut_match_temp_51 is not None:  #699 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #699 (line in Coconut source)
                                        _coconut_match_check_8 = True  #699 (line in Coconut source)
            if _coconut_match_check_8:  #699 (line in Coconut source)

                return "\n"  #699 (line in Coconut source)

        if not _coconut_match_check_8:  #700 (line in Coconut source)
            if _coconut_match_args_len == 3:  #700 (line in Coconut source)
                if _coconut_match_args[2] is False:  #700 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #700 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, NewlineMode):  #700 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is NewlineMode and _coconut.len(_coconut_match_temp_52) == 2 else _coconut_match_data_fields(_coconut_match_temp_52, NewlineMode, 'NewlineMode', 2)  #700 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #700 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_match_temp_53[0]  #700 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_54, CRLF):  #700 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is CRLF and _coconut.len(_coconut_match_temp_54) == 0 else _coconut_match_data_fields(_coconut_match_temp_54, CRLF, 'CRLF', 0)  #700 (line in Coconut source)
                                if _coconut_match_temp_55 is not None:  #700 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #700 (line in Coconut source)
                                        _coconut_match_check_8 = True  #700 (line in Coconut source)
            if _coconut_match_check_8:  #700 (line in Coconut source)

                return None  #700 (line in Coconut source)

        if not _coconut_match_check_8:  #701 (line in Coconut source)
            if _coconut_match_args_len == 3:  #701 (line in Coconut source)
                if _coconut_match_args[1] is False:  #701 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #701 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, NewlineMode):  #701 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is NewlineMode and _coconut.len(_coconut_match_temp_56) == 2 else _coconut_match_data_fields(_coconut_match_temp_56, NewlineMode, 'NewlineMode', 2)  #701 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #701 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_match_temp_57[1]  #701 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_58, LF):  #701 (line in Coconut source)
                                _coconut_match_temp_59 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is LF and _coconut.len(_coconut_match_temp_58) == 0 else _coconut_match_data_fields(_coconut_match_temp_58, LF, 'LF', 0)  #701 (line in Coconut source)
                                if _coconut_match_temp_59 is not None:  #701 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #701 (line in Coconut source)
                                        _coconut_match_check_8 = True  #701 (line in Coconut source)
            if _coconut_match_check_8:  #701 (line in Coconut source)

                return "\n"  #701 (line in Coconut source)

        if not _coconut_match_check_8:  #702 (line in Coconut source)
            if _coconut_match_args_len == 3:  #702 (line in Coconut source)
                if _coconut_match_args[1] is False:  #702 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0]  #702 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, NewlineMode):  #702 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is NewlineMode and _coconut.len(_coconut_match_temp_60) == 2 else _coconut_match_data_fields(_coconut_match_temp_60, NewlineMode, 'NewlineMode', 2)  #702 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #702 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_61[1]  #702 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_62, CRLF):  #702 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is CRLF and _coconut.len(_coconut_match_temp_62) == 0 else _coconut_match_data_fields(_coconut_match_temp_62, CRLF, 'CRLF', 0)  #702 (line in Coconut source)
                                if _coconut_match_temp_63 is not None:  #702 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #702 (line in Coconut source)
                                        _coconut_match_check_8 = True  #702 (line in Coconut source)
            if _coconut_match_check_8:  #702 (line in Coconut source)

                return "\r\n"  #702 (line in Coconut source)

        if not _coconut_match_check_8:  #703 (line in Coconut source)
            if _coconut_match_args_len == 3:  #703 (line in Coconut source)
                if not _coconut_match_kwargs:  #703 (line in Coconut source)
                    _coconut_match_check_8 = True  #703 (line in Coconut source)
            if _coconut_match_check_8:  #703 (line in Coconut source)

                raise _io_error(  #704 (line in Coconut source)
                    UnsupportedOperation(),  #705 (line in Coconut source)
                    "hSetNewlineMode",  #706 (line in Coconut source)
                    "a handle for both reading and writing has to translate both")  #707 (line in Coconut source)



        if _coconut_match_check_8 is False:  #694 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _python_newline', _coconut_match_args, _coconut_match_kwargs)  #694 (line in Coconut source)




@_coconut_tco  #711 (line in Coconut source)
def _set_newline_mode(handle: T.Any, mode: NewlineMode) -> Unit:  #711 (line in Coconut source)
    file = _file(handle, "hSetNewlineMode")  #712 (line in Coconut source)
    return _coconut_tail_call_of(_reconfigure)(  #713 (line in Coconut source)
        handle,  #714 (line in Coconut source)
        "hSetNewlineMode",  #715 (line in Coconut source)
        newline=_python_newline(mode, file.readable(), file.writable()))  #716 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_newline_mode)  #711 (line in Coconut source)


@_coconut_tco  #720 (line in Coconut source)
def hSetNewlineMode(handle: T.Any, mode: NewlineMode) -> IO[Unit]:  #720 (line in Coconut source)
    """
    hSetNewlineMode :: Handle -> NewlineMode -> IO ()
    -- (reading CRLF newlines also accepts "\\n" and "\\r", as Python does)
    """  #724 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_newline_mode(handle, mode))  #725 (line in Coconut source)


# Temporary files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetNewlineMode)  #720 (line in Coconut source)


def _open_temp(  #731 (line in Coconut source)
    directory: str,  #732 (line in Coconut source)
    template: str,  #733 (line in Coconut source)
    binary: bool,  #734 (line in Coconut source)
    private: bool) -> (  #735 (line in Coconut source)
    _coconut.typing.Tuple[str, T.Any]):  #736 (line in Coconut source)
    stem, ext = _os.path.splitext(template)  #737 (line in Coconut source)
    fd, path = _tempfile.mkstemp(ext, stem, directory)  #738 (line in Coconut source)
    if not private:  #739 (line in Coconut source)
        umask = _os.umask(0)  #740 (line in Coconut source)
        _os.umask(umask)  #741 (line in Coconut source)
        _os.chmod(path, 0o666 & ~umask)  #742 (line in Coconut source)
    return (path, _os.fdopen(fd, "w+b" if binary else "w+"))  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_temp)  #731 (line in Coconut source)


@_coconut_tco  #746 (line in Coconut source)
def openTempFile(directory: str, template: str) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #746 (line in Coconut source)
    """
    openTempFile :: FilePath -> String -> IO (FilePath, Handle)
    -- creates a file in dir with a new name like template's, readable only
    --  by its owner, and opens it for reading and writing; e.g.
    --  openTempFile("/tmp", "foo.ext") makes something like /tmp/fooXYZ.ext.
    --  Deleting it is up to you
    """  #753 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, False, True))  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openTempFile)  #746 (line in Coconut source)


@_coconut_tco  #757 (line in Coconut source)
def openBinaryTempFile(directory: str, template: str) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #757 (line in Coconut source)
    """
    openBinaryTempFile :: FilePath -> String -> IO (FilePath, Handle)
    """  #760 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, True, True))  #761 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryTempFile)  #757 (line in Coconut source)


@_coconut_tco  #764 (line in Coconut source)
def openTempFileWithDefaultPermissions(  #764 (line in Coconut source)
    directory: str,  #765 (line in Coconut source)
    template: str  #766 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #767 (line in Coconut source)
    """
    openTempFileWithDefaultPermissions :: FilePath -> String -> IO (FilePath, Handle)
    """  #770 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, False, False))  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openTempFileWithDefaultPermissions)  #764 (line in Coconut source)


@_coconut_tco  #774 (line in Coconut source)
def openBinaryTempFileWithDefaultPermissions(  #774 (line in Coconut source)
    directory: str,  #775 (line in Coconut source)
    template: str  #776 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #777 (line in Coconut source)
    """
    openBinaryTempFileWithDefaultPermissions :: FilePath -> String -> IO (FilePath, Handle)
    """  #780 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open_temp(directory, template, True, False))  #781 (line in Coconut source)


# Terminals:


#: the termios module, where there is one (not on Windows)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryTempFileWithDefaultPermissions)  #774 (line in Coconut source)


_termios: T.Any = safe_call(_importlib.import_module, "termios").result_or(None)  #788 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #788 (line in Coconut source)


@_coconut_tco  #791 (line in Coconut source)
def _termios_attrs(handle: T.Any) -> T.Any:  #791 (line in Coconut source)
    """The handle's terminal attributes, or None if it isn't a terminal (or termios is missing)."""  #792 (line in Coconut source)
    if _termios is not None and (hasattr)(handle, "isatty") and handle.isatty():  #795 (line in Coconut source)
        return _coconut_tail_call_of(_termios.tcgetattr)(  #793 (line in Coconut source)
            handle.fileno())  #794 (line in Coconut source)
    return None  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_termios_attrs)  #791 (line in Coconut source)


def _get_echo(handle: T.Any) -> bool:  #798 (line in Coconut source)
    _coconut_where_attrs_0 = _termios_attrs(handle)  #800 (line in Coconut source)


    return _coconut_where_attrs_0 is None or bool(_coconut_where_attrs_0[3] & _termios.ECHO)  #799 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_echo)  #798 (line in Coconut source)


@_coconut_tco  #803 (line in Coconut source)
def hGetEcho(handle: T.Any) -> IO[bool]:  #803 (line in Coconut source)
    """
    hGetEcho :: Handle -> IO Bool
    -- whether the terminal echoes input (True for handles that aren't terminals)
    """  #807 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_echo(handle))  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetEcho)  #803 (line in Coconut source)


def _set_echo(handle: T.Any, echo: bool) -> (_coconut.typing.Tuple[()]):  #811 (line in Coconut source)
    attrs = _termios_attrs(handle)  #812 (line in Coconut source)
    if attrs is not None:  #813 (line in Coconut source)
        lflag = attrs[3] | _termios.ECHO if echo else attrs[3] & ~_termios.ECHO  #814 (line in Coconut source)
        _termios.tcsetattr(  #815 (line in Coconut source)
            handle.fileno(), _termios.TCSANOW, attrs[:3] + [lflag,] + attrs[4:])  #816 (line in Coconut source)
    return ()  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_echo)  #811 (line in Coconut source)


@_coconut_tco  #821 (line in Coconut source)
def hSetEcho(handle: T.Any, echo: bool) -> IO[Unit]:  #821 (line in Coconut source)
    """
    hSetEcho :: Handle -> Bool -> IO ()
    -- turns terminal echo on or off (does nothing for handles that aren't
    --  terminals), as for reading a password
    """  #826 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_echo(handle, echo))  #827 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetEcho)  #821 (line in Coconut source)


__all__ = [  #830 (line in Coconut source)
    "IO",  #831 (line in Coconut source)
    "asIO",  #832 (line in Coconut source)
    "unIO",  #833 (line in Coconut source)
    "runIO",  #834 (line in Coconut source)
    "fixIO",  #835 (line in Coconut source)
    "putStr",  #836 (line in Coconut source)
    "putChar",  #837 (line in Coconut source)
    "putStrLn",  #838 (line in Coconut source)
    "print",  #839 (line in Coconut source)
    "getChar",  #840 (line in Coconut source)
    "getLine",  #841 (line in Coconut source)
    "getContents",  #842 (line in Coconut source)
    "interact",  #843 (line in Coconut source)
    "readIO",  #844 (line in Coconut source)
    "readLn",  #845 (line in Coconut source)
    "FilePath",  #846 (line in Coconut source)
    "readFile",  #847 (line in Coconut source)
    "readFile_",  #848 (line in Coconut source)
    "writeFile",  #849 (line in Coconut source)
    "appendFile",  #850 (line in Coconut source)
    "IOError",  #851 (line in Coconut source)
    "ioError",  #852 (line in Coconut source)
    "userError",  #853 (line in Coconut source)
    "Handle",  #854 (line in Coconut source)
    "stdin",  #855 (line in Coconut source)
    "stdout",  #856 (line in Coconut source)
    "stderr",  #857 (line in Coconut source)
    "IOMode",  #858 (line in Coconut source)
    "ReadMode",  #859 (line in Coconut source)
    "WriteMode",  #860 (line in Coconut source)
    "AppendMode",  #861 (line in Coconut source)
    "ReadWriteMode",  #862 (line in Coconut source)
    "BufferMode",  #863 (line in Coconut source)
    "NoBuffering",  #864 (line in Coconut source)
    "LineBuffering",  #865 (line in Coconut source)
    "BlockBuffering",  #866 (line in Coconut source)
    "openFile",  #867 (line in Coconut source)
    "openBinaryFile",  #868 (line in Coconut source)
    "hClose",  #869 (line in Coconut source)
    "withFile",  #870 (line in Coconut source)
    "hGetLine",  #871 (line in Coconut source)
    "hGetContents",  #872 (line in Coconut source)
    "hGetContents_",  #873 (line in Coconut source)
    "hGetChar",  #874 (line in Coconut source)
    "hIsEOF",  #875 (line in Coconut source)
    "isEOF",  #876 (line in Coconut source)
    "hPutStr",  #877 (line in Coconut source)
    "hPutStrLn",  #878 (line in Coconut source)
    "hPutChar",  #879 (line in Coconut source)
    "hPrint",  #880 (line in Coconut source)
    "hFlush",  #881 (line in Coconut source)
    "hSetBuffering",  #882 (line in Coconut source)
    "hGetEcho",  #883 (line in Coconut source)
    "hSetEcho",  #884 (line in Coconut source)
    "getContents_",  #885 (line in Coconut source)
    "withBinaryFile",  #886 (line in Coconut source)
    "hLookAhead",  #887 (line in Coconut source)
    "hWaitForInput",  #888 (line in Coconut source)
    "hReady",  #889 (line in Coconut source)
    "hGetBuffering",  #890 (line in Coconut source)
    "SeekMode",  #891 (line in Coconut source)
    "AbsoluteSeek",  #892 (line in Coconut source)
    "RelativeSeek",  #893 (line in Coconut source)
    "SeekFromEnd",  #894 (line in Coconut source)
    "hTell",  #895 (line in Coconut source)
    "hSeek",  #896 (line in Coconut source)
    "HandlePosn",  #897 (line in Coconut source)
    "hGetPosn",  #898 (line in Coconut source)
    "hSetPosn",  #899 (line in Coconut source)
    "hFileSize",  #900 (line in Coconut source)
    "hSetFileSize",  #901 (line in Coconut source)
    "hIsOpen",  #902 (line in Coconut source)
    "hIsClosed",  #903 (line in Coconut source)
    "hIsReadable",  #904 (line in Coconut source)
    "hIsWritable",  #905 (line in Coconut source)
    "hIsSeekable",  #906 (line in Coconut source)
    "hIsTerminalDevice",  #907 (line in Coconut source)
    "hShow",  #908 (line in Coconut source)
    "TextEncoding",  #909 (line in Coconut source)
    "latin1",  #910 (line in Coconut source)
    "utf8",  #911 (line in Coconut source)
    "utf8_bom",  #912 (line in Coconut source)
    "utf16",  #913 (line in Coconut source)
    "utf16le",  #914 (line in Coconut source)
    "utf16be",  #915 (line in Coconut source)
    "utf32",  #916 (line in Coconut source)
    "utf32le",  #917 (line in Coconut source)
    "utf32be",  #918 (line in Coconut source)
    "char8",  #919 (line in Coconut source)
    "localeEncoding",  #920 (line in Coconut source)
    "mkTextEncoding",  #921 (line in Coconut source)
    "hSetEncoding",  #922 (line in Coconut source)
    "hGetEncoding",  #923 (line in Coconut source)
    "hSetBinaryMode",  #924 (line in Coconut source)
    "Newline",  #925 (line in Coconut source)
    "LF",  #926 (line in Coconut source)
    "CRLF",  #927 (line in Coconut source)
    "NewlineMode",  #928 (line in Coconut source)
    "nativeNewline",  #929 (line in Coconut source)
    "universalNewlineMode",  #930 (line in Coconut source)
    "nativeNewlineMode",  #931 (line in Coconut source)
    "noNewlineTranslation",  #932 (line in Coconut source)
    "hSetNewlineMode",  #933 (line in Coconut source)
    "openTempFile",  #934 (line in Coconut source)
    "openBinaryTempFile",  #935 (line in Coconut source)
    "openTempFileWithDefaultPermissions",  #936 (line in Coconut source)
    "openBinaryTempFileWithDefaultPermissions"]  #937 (line in Coconut source)
