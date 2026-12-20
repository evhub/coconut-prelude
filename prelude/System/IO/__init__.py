#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe133f825

# Compiled with Coconut version 3.3.1-post_dev12
# This file was compiled from ../../../prelude-source/System/IO/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO: the IO monad, file handles, and input/output.

Handles are Python file objects; stdin, stdout, and stderr always refer
to the current sys.stdin, sys.stdout, and sys.stderr.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev12', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)
import sys as _sys  #9 (line in Coconut source)
import importlib as _importlib  #10 (line in Coconut source)

from prelude.base.io import IO  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import asIO  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import unIO  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import runIO  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import fixIO  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import putStr  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import putChar  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import putStrLn  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import print  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import getChar  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import getLine  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import getContents  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import interact  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import readIO  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import readLn  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import FilePath  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import readFile  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import writeFile  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import appendFile  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import IOError  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import ioError  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.io import userError  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.show import show  #36 (line in Coconut source)
from prelude.base.ioerror import _eof_error  #37 (line in Coconut source)
from prelude.base.types import Maybe  #38 (line in Coconut source)
from prelude.Control.Exception import bracket  #39 (line in Coconut source)


Handle = T.IO  #42 (line in Coconut source)


class _StdHandle():  #45 (line in Coconut source)
    """A handle that always refers to the current sys.<name>."""  #46 (line in Coconut source)
    __slots__ = ("_name",)  #47 (line in Coconut source)

    def __init__(self, name: str) -> None:  #49 (line in Coconut source)
        self._name = name  # NOQA (initialization)  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __getattr__(self, attr: str) -> T.Any:  #52 (line in Coconut source)
        return _coconut_tail_call_of(getattr)(getattr(_sys, self._name), attr)  #52 (line in Coconut source)


    def __repr__(self) -> str:  #54 (line in Coconut source)
        return "<" + self._name + ">"  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #54 (line in Coconut source)

stdin: T.Any = _StdHandle("stdin")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
stdout: T.Any = _StdHandle("stdout")  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
stderr: T.Any = _StdHandle("stderr")  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


class _coconut_union_IOMode(_coconut.union_base):  #62 (line in Coconut source)
    """
    data IOMode = ReadMode | WriteMode | AppendMode | ReadWriteMode
    """  #65 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    if TYPE_CHECKING:  #62 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ReadMode], _coconut.typing.Type[WriteMode], _coconut.typing.Type[AppendMode], _coconut.typing.Type[ReadWriteMode]], ...]]'  #62 (line in Coconut source)
    else:  #62 (line in Coconut source)
        _coconut_union_variants = ('ReadMode', 'WriteMode', 'AppendMode', 'ReadWriteMode')  #62 (line in Coconut source)
_coconut_union_IOMode.__name__ = _coconut_union_IOMode.__qualname__ = _coconut_py_str('IOMode')  #62 (line in Coconut source)
class ReadMode(_coconut_union_IOMode, _coconut.collections.namedtuple("ReadMode", ()), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ()  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)

class WriteMode(_coconut_union_IOMode, _coconut.collections.namedtuple("WriteMode", ()), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ()  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)

class AppendMode(_coconut_union_IOMode, _coconut.collections.namedtuple("AppendMode", ()), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ()  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

class ReadWriteMode(_coconut_union_IOMode, _coconut.collections.namedtuple("ReadWriteMode", ()), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ()  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)



if TYPE_CHECKING:  #62 (line in Coconut source)
    IOMode = ReadMode | WriteMode | AppendMode | ReadWriteMode  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    _coconut_union_IOMode.__union_variants__ = (ReadMode, WriteMode, AppendMode, ReadWriteMode)  #62 (line in Coconut source)
    IOMode = _coconut_union_IOMode  #62 (line in Coconut source)

class _coconut_union_BufferMode(_coconut.union_base):  #72 (line in Coconut source)
    """
    data BufferMode = NoBuffering | LineBuffering | BlockBuffering (Maybe Int)
    """  #75 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoBuffering], _coconut.typing.Type[LineBuffering], _coconut.typing.Type[BlockBuffering]], ...]]'  #72 (line in Coconut source)
    else:  #72 (line in Coconut source)
        _coconut_union_variants = ('NoBuffering', 'LineBuffering', 'BlockBuffering')  #72 (line in Coconut source)
_coconut_union_BufferMode.__name__ = _coconut_union_BufferMode.__qualname__ = _coconut_py_str('BufferMode')  #72 (line in Coconut source)
class NoBuffering(_coconut_union_BufferMode, _coconut.collections.namedtuple("NoBuffering", ()), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

class LineBuffering(_coconut_union_BufferMode, _coconut.collections.namedtuple("LineBuffering", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

class BlockBuffering(_coconut_union_BufferMode, _coconut.typing.NamedTuple("BlockBuffering", [("size", 'Maybe[int]')]), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('size',)  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)



if TYPE_CHECKING:  #72 (line in Coconut source)
    BufferMode = NoBuffering | LineBuffering | BlockBuffering  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    _coconut_union_BufferMode.__union_variants__ = (NoBuffering, LineBuffering, BlockBuffering)  #72 (line in Coconut source)
    BufferMode = _coconut_union_BufferMode  #72 (line in Coconut source)

if TYPE_CHECKING:  #81 (line in Coconut source)
    def _python_mode(mode: IOMode) -> str:  #81 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #81 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(mode: IOMode) -> None:  #81 (line in Coconut source)
        if _coconut.isinstance(mode, ReadMode):  #81 (line in Coconut source)
            pass  #81 (line in Coconut source)
        elif _coconut.isinstance(mode, WriteMode):  #81 (line in Coconut source)
            pass  #81 (line in Coconut source)
        elif _coconut.isinstance(mode, AppendMode):  #81 (line in Coconut source)
            pass  #81 (line in Coconut source)
        elif _coconut.isinstance(mode, ReadWriteMode):  #81 (line in Coconut source)
            pass  #81 (line in Coconut source)
        else:  #81 (line in Coconut source)
            _coconut.match_must_be_total(mode)  #81 (line in Coconut source)

else:  #81 (line in Coconut source)
    @_coconut_mark_as_match  #81 (line in Coconut source)
    def _python_mode(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #81 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #81 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #81 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_1 = ReadMode  #83 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, _coconut_match_temp_1)):  #83 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                _coconut_match_check_0 = False  #83 (line in Coconut source)
                if not _coconut_match_check_0:  #83 (line in Coconut source)
                    if _coconut_match_temp_2:  #83 (line in Coconut source)
                        if TYPE_CHECKING:  #83 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_0, ReadMode)  #83 (line in Coconut source)
                        _coconut_match_temp_3 = (_coconut_tuple_len(_coconut_match_temp_0) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_0) <= _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_0, i) == _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_0, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_0) == 0  #83 (line in Coconut source)
                        if _coconut_match_temp_3:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)

                if not _coconut_match_check_0 and not TYPE_CHECKING:  #83 (line in Coconut source)
                    if not _coconut_match_temp_2:  #83 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_self_match(ReadMode, _coconut_match_temp_0)  # type: _coconut.bool  #83 (line in Coconut source)
                        _coconut_match_check_0 = True  #83 (line in Coconut source)
                    if _coconut_match_check_0:  #83 (line in Coconut source)
                        _coconut_match_check_0 = False  #83 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #83 (line in Coconut source)
                            if _coconut_match_temp_4:  #83 (line in Coconut source)
                                _coconut_match_check_0 = True  #83 (line in Coconut source)

                        if not _coconut_match_check_0:  #83 (line in Coconut source)
                            if not _coconut_match_temp_4:  #83 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut.getattr(ReadMode, '__match_args__', ())  # type: _coconut.typing.Any  #83 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple):  #83 (line in Coconut source)
                                    raise _coconut.TypeError("ReadMode.__match_args__ must be a tuple")  #83 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_5) < 0:  #83 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'ReadMode' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #83 (line in Coconut source)
                                _coconut_match_check_0 = True  #83 (line in Coconut source)





            if _coconut_match_check_0:  #83 (line in Coconut source)

                    return "r"  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if not TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 1)  #84 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], WriteMode)):  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
                if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #84 (line in Coconut source)
                    _coconut_match_temp_7 = WriteMode  #84 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, _coconut_match_temp_7)):  #84 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_7, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_7)  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    _coconut_match_check_0 = False  #84 (line in Coconut source)
                    if not _coconut_match_check_0:  #84 (line in Coconut source)
                        if _coconut_match_temp_8:  #84 (line in Coconut source)
                            if TYPE_CHECKING:  #84 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_6, WriteMode)  #84 (line in Coconut source)
                            _coconut_match_temp_9 = (_coconut_tuple_len(_coconut_match_temp_6) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_6, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_6) <= _coconut.len(_coconut.getattr(_coconut_match_temp_6, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_6, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_6, i) == _coconut.getattr(_coconut_match_temp_6, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_6, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_6, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_6) == 0  #84 (line in Coconut source)
                            if _coconut_match_temp_9:  #84 (line in Coconut source)
                                _coconut_match_check_0 = True  #84 (line in Coconut source)

                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #84 (line in Coconut source)
                        if not _coconut_match_temp_8:  #84 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_self_match(WriteMode, _coconut_match_temp_6)  # type: _coconut.bool  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
                        if _coconut_match_check_0:  #84 (line in Coconut source)
                            _coconut_match_check_0 = False  #84 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #84 (line in Coconut source)
                                if _coconut_match_temp_10:  #84 (line in Coconut source)
                                    _coconut_match_check_0 = True  #84 (line in Coconut source)

                            if not _coconut_match_check_0:  #84 (line in Coconut source)
                                if not _coconut_match_temp_10:  #84 (line in Coconut source)
                                    _coconut_match_temp_11 = _coconut.getattr(WriteMode, '__match_args__', ())  # type: _coconut.typing.Any  #84 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple):  #84 (line in Coconut source)
                                        raise _coconut.TypeError("WriteMode.__match_args__ must be a tuple")  #84 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_11) < 0:  #84 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'WriteMode' only supports %s)" % (_coconut.len(_coconut_match_temp_11),))  #84 (line in Coconut source)
                                    _coconut_match_check_0 = True  #84 (line in Coconut source)





            if _coconut_match_check_0:  #84 (line in Coconut source)

                    return "w"  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], AppendMode)):  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
                if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #85 (line in Coconut source)
                    _coconut_match_temp_13 = AppendMode  #85 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, _coconut_match_temp_13)):  #85 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.getattr(_coconut_match_temp_13, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_13)  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)
                    _coconut_match_check_0 = False  #85 (line in Coconut source)
                    if not _coconut_match_check_0:  #85 (line in Coconut source)
                        if _coconut_match_temp_14:  #85 (line in Coconut source)
                            if TYPE_CHECKING:  #85 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_12, AppendMode)  #85 (line in Coconut source)
                            _coconut_match_temp_15 = (_coconut_tuple_len(_coconut_match_temp_12) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_12) <= _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_12, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_12, i) == _coconut.getattr(_coconut_match_temp_12, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_12, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_12) == 0  #85 (line in Coconut source)
                            if _coconut_match_temp_15:  #85 (line in Coconut source)
                                _coconut_match_check_0 = True  #85 (line in Coconut source)

                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #85 (line in Coconut source)
                        if not _coconut_match_temp_14:  #85 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_self_match(AppendMode, _coconut_match_temp_12)  # type: _coconut.bool  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                        if _coconut_match_check_0:  #85 (line in Coconut source)
                            _coconut_match_check_0 = False  #85 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #85 (line in Coconut source)
                                if _coconut_match_temp_16:  #85 (line in Coconut source)
                                    _coconut_match_check_0 = True  #85 (line in Coconut source)

                            if not _coconut_match_check_0:  #85 (line in Coconut source)
                                if not _coconut_match_temp_16:  #85 (line in Coconut source)
                                    _coconut_match_temp_17 = _coconut.getattr(AppendMode, '__match_args__', ())  # type: _coconut.typing.Any  #85 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_17, _coconut.tuple):  #85 (line in Coconut source)
                                        raise _coconut.TypeError("AppendMode.__match_args__ must be a tuple")  #85 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_17) < 0:  #85 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'AppendMode' only supports %s)" % (_coconut.len(_coconut_match_temp_17),))  #85 (line in Coconut source)
                                    _coconut_match_check_0 = True  #85 (line in Coconut source)





            if _coconut_match_check_0:  #85 (line in Coconut source)

                    return "a"  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], ReadWriteMode)):  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
                if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #86 (line in Coconut source)
                    _coconut_match_temp_19 = ReadWriteMode  #86 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, _coconut_match_temp_19)):  #86 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut.getattr(_coconut_match_temp_19, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_19)  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    _coconut_match_check_0 = False  #86 (line in Coconut source)
                    if not _coconut_match_check_0:  #86 (line in Coconut source)
                        if _coconut_match_temp_20:  #86 (line in Coconut source)
                            if TYPE_CHECKING:  #86 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_18, ReadWriteMode)  #86 (line in Coconut source)
                            _coconut_match_temp_21 = (_coconut_tuple_len(_coconut_match_temp_18) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_18) <= _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_18, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_18, i) == _coconut.getattr(_coconut_match_temp_18, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_18, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_18) == 0  #86 (line in Coconut source)
                            if _coconut_match_temp_21:  #86 (line in Coconut source)
                                _coconut_match_check_0 = True  #86 (line in Coconut source)

                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #86 (line in Coconut source)
                        if not _coconut_match_temp_20:  #86 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_self_match(ReadWriteMode, _coconut_match_temp_18)  # type: _coconut.bool  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                        if _coconut_match_check_0:  #86 (line in Coconut source)
                            _coconut_match_check_0 = False  #86 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #86 (line in Coconut source)
                                if _coconut_match_temp_22:  #86 (line in Coconut source)
                                    _coconut_match_check_0 = True  #86 (line in Coconut source)

                            if not _coconut_match_check_0:  #86 (line in Coconut source)
                                if not _coconut_match_temp_22:  #86 (line in Coconut source)
                                    _coconut_match_temp_23 = _coconut.getattr(ReadWriteMode, '__match_args__', ())  # type: _coconut.typing.Any  #86 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_23, _coconut.tuple):  #86 (line in Coconut source)
                                        raise _coconut.TypeError("ReadWriteMode.__match_args__ must be a tuple")  #86 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_23) < 0:  #86 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'ReadWriteMode' only supports %s)" % (_coconut.len(_coconut_match_temp_23),))  #86 (line in Coconut source)
                                    _coconut_match_check_0 = True  #86 (line in Coconut source)





            if _coconut_match_check_0:  #86 (line in Coconut source)

                    return "r+"  #86 (line in Coconut source)


# Opening and closing files:



        if _coconut_match_check_0 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _python_mode:', _coconut_match_args)  #81 (line in Coconut source)




@_coconut_tco  #92 (line in Coconut source)
def openFile(path: str, mode: IOMode) -> IO:  #92 (line in Coconut source)
    """
    openFile :: FilePath -> IOMode -> IO Handle
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: open(path, _python_mode(mode)))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openFile)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def openBinaryFile(path: str, mode: IOMode) -> IO:  #99 (line in Coconut source)
    """
    openBinaryFile :: FilePath -> IOMode -> IO Handle
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: open(path, _python_mode(mode) + "b"))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryFile)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def hClose(handle: T.Any) -> IO:  #106 (line in Coconut source)
    """
    hClose :: Handle -> IO ()
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: handle.close() or ())  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClose)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def withFile(path: str, mode: IOMode, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #113 (line in Coconut source)
    """
    withFile :: FilePath -> IOMode -> (Handle -> IO r) -> IO r
    -- the handle is closed when func's action finishes (or raises)
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(openFile(path, mode), hClose, func)  #118 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFile)  #113 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def hGetLine(handle: T.Any) -> IO:  #124 (line in Coconut source)
    """
    hGetLine :: Handle -> IO String
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_line(handle))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetLine)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _get_line(handle: T.Any) -> str:  #131 (line in Coconut source)
    line = handle.readline()  #132 (line in Coconut source)
    if not line:  #133 (line in Coconut source)
        raise _eof_error("hGetLine", handle)  #134 (line in Coconut source)
    return _coconut_tail_call_of(line.removesuffix)("\n")  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_line)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def hGetContents(handle: T.Any) -> IO:  #138 (line in Coconut source)
    """
    hGetContents :: Handle -> IO String
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: handle.read())  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetContents)  #138 (line in Coconut source)


hGetContents_ = hGetContents  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def hGetChar(handle: T.Any) -> IO:  #148 (line in Coconut source)
    """
    hGetChar :: Handle -> IO Char
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_char(handle))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetChar)  #148 (line in Coconut source)


def _get_char(handle: T.Any) -> str:  #155 (line in Coconut source)
    c = handle.read(1)  #156 (line in Coconut source)
    if not c:  #157 (line in Coconut source)
        raise _eof_error("hGetChar", handle)  #158 (line in Coconut source)
    return c  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_char)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def hIsEOF(handle: T.Any) -> IO:  #162 (line in Coconut source)
    """
    hIsEOF :: Handle -> IO Bool
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _is_eof(handle))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIsEOF)  #162 (line in Coconut source)


def _is_eof(handle: T.Any) -> bool:  #169 (line in Coconut source)
    if handle.seekable():  #170 (line in Coconut source)
        pos = handle.tell()  #171 (line in Coconut source)
        at_end = not handle.read(1)  #172 (line in Coconut source)
        handle.seek(pos)  #173 (line in Coconut source)
        return at_end  #174 (line in Coconut source)
    return not handle.buffer.peek(1) if (hasattr)(handle, "buffer") else False  #175 (line in Coconut source)


#: isEOF :: IO Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_eof)  #169 (line in Coconut source)


isEOF: IO = IO(lambda: _is_eof(_sys.stdin))  #179 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)


readFile_ = readFile  #182 (line in Coconut source)


# Writing:


@_coconut_tco  #188 (line in Coconut source)
def hPutStr(handle: T.Any, s: str) -> IO:  #188 (line in Coconut source)
    """
    hPutStr :: Handle -> String -> IO ()
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: handle.write(s) and ())  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStr)  #188 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def hPutStrLn(handle: T.Any, s: str) -> IO:  #195 (line in Coconut source)
    """
    hPutStrLn :: Handle -> String -> IO ()
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(handle, s + "\n")  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStrLn)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def hPutChar(handle: T.Any, c: str) -> IO:  #202 (line in Coconut source)
    """
    hPutChar :: Handle -> Char -> IO ()
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(handle, c)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutChar)  #202 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def hPrint(handle: T.Any, x: T.Any) -> IO:  #209 (line in Coconut source)
    """
    hPrint :: Show a => Handle -> a -> IO ()
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(hPutStrLn)(handle, show(x))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPrint)  #209 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def hFlush(handle: T.Any) -> IO:  #216 (line in Coconut source)
    """
    hFlush :: Handle -> IO ()
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: handle.flush() or ())  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hFlush)  #216 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def hSetBuffering(handle: T.Any, mode: BufferMode) -> IO:  #223 (line in Coconut source)
    """
    hSetBuffering :: Handle -> BufferMode -> IO ()
    -- only line buffering can be changed on text handles in Python; other
    --  modes are accepted (and flush the handle) for compatibility
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_buffering(handle, mode))  #229 (line in Coconut source)


#: the termios module, where there is one (not on Windows)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetBuffering)  #223 (line in Coconut source)


_termios: T.Any = safe_call(_importlib.import_module, "termios").result_or(None)  #233 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #233 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _termios_attrs(handle: T.Any) -> T.Any:  #236 (line in Coconut source)
    """The handle's terminal attributes, or None if it isn't a terminal (or termios is missing)."""  #237 (line in Coconut source)
    if _termios is not None and (hasattr)(handle, "isatty") and handle.isatty():  #238 (line in Coconut source)
        return _coconut_tail_call_of(_termios.tcgetattr)(handle.fileno())  #238 (line in Coconut source)
    return None  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_termios_attrs)  #236 (line in Coconut source)


def _get_echo(handle: T.Any) -> bool:  #243 (line in Coconut source)
    _coconut_where_attrs_0 = _termios_attrs(handle)  #245 (line in Coconut source)


    return _coconut_where_attrs_0 is None or bool(_coconut_where_attrs_0[3] & _termios.ECHO)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_echo)  #243 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def hGetEcho(handle: T.Any) -> IO:  #248 (line in Coconut source)
    """
    hGetEcho :: Handle -> IO Bool
    -- whether the terminal echoes input (True for handles that aren't terminals)
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_echo(handle))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetEcho)  #248 (line in Coconut source)


def _set_echo(handle: T.Any, echo: bool) -> T.Tuple[()]:  #256 (line in Coconut source)
    attrs = _termios_attrs(handle)  #257 (line in Coconut source)
    if attrs is not None:  #258 (line in Coconut source)
        lflag = attrs[3] | _termios.ECHO if echo else attrs[3] & ~_termios.ECHO  #259 (line in Coconut source)
        _termios.tcsetattr(handle.fileno(), _termios.TCSANOW, attrs[:3] + [lflag,] + attrs[4:])  #260 (line in Coconut source)
    return ()  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_echo)  #256 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def hSetEcho(handle: T.Any, echo: bool) -> IO:  #264 (line in Coconut source)
    """
    hSetEcho :: Handle -> Bool -> IO ()
    -- turns terminal echo on or off (does nothing for handles that aren't
    --  terminals), as for reading a password
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_echo(handle, echo))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetEcho)  #264 (line in Coconut source)


def _set_buffering(handle: T.Any, mode: BufferMode) -> T.Tuple[()]:  #273 (line in Coconut source)
    if (hasattr)(handle, "reconfigure"):  #274 (line in Coconut source)
        handle.reconfigure(line_buffering=(isinstance)(mode, LineBuffering))  #275 (line in Coconut source)
    handle.flush()  #276 (line in Coconut source)
    return ()  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_buffering)  #273 (line in Coconut source)


__all__ = ["IO", "asIO", "unIO", "runIO", "fixIO", "putStr", "putChar", "putStrLn", "print", "getChar", "getLine", "getContents", "interact", "readIO", "readLn", "FilePath", "readFile", "readFile_", "writeFile", "appendFile", "IOError", "ioError", "userError", "Handle", "stdin", "stdout", "stderr", "IOMode", "ReadMode", "WriteMode", "AppendMode", "ReadWriteMode", "BufferMode", "NoBuffering", "LineBuffering", "BlockBuffering", "openFile", "openBinaryFile", "hClose", "withFile", "hGetLine", "hGetContents", "hGetContents_", "hGetChar", "hIsEOF", "isEOF", "hPutStr", "hPutStrLn", "hPutChar", "hPrint", "hFlush", "hSetBuffering", "hGetEcho", "hSetEcho"]  #280 (line in Coconut source)
