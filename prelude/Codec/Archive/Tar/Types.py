#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xde9362ca

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Codec/Archive/Tar/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Archive.Tar.Types: what's in a tar archive, which
prelude.Codec.Archive.Tar and its Entry module re-export.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import os as _os  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.deriving import Bounded  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Enum  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import either  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)

#: type FileSize = Int64 -- in bytes
FileSize = int  #13 (line in Coconut source)

#: type Permissions = FileMode -- such as 0o644
Permissions = int  #16 (line in Coconut source)

#: type EpochTime = Int64 -- in seconds since 1970
EpochTime = int  #19 (line in Coconut source)

#: type DevMajor = Int
DevMajor = int  #22 (line in Coconut source)

#: type DevMinor = Int
DevMinor = int  #25 (line in Coconut source)

#: type TypeCode = Char
TypeCode = str  #28 (line in Coconut source)


# Entries:


class Ownership(_coconut.typing.NamedTuple("Ownership", [("ownerName", 'str'), ("groupName", 'str'), ("ownerId", 'int'), ("groupId", 'int')])):  #34 (line in Coconut source)
    """
    data Ownership = Ownership {ownerName, groupName :: String, ownerId, groupId :: Int}
    """  #37 (line in Coconut source)


    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('ownerName', 'groupName', 'ownerId', 'groupId')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        ownerName: str  #34 (line in Coconut source)
        groupName: str  #34 (line in Coconut source)
        ownerId: int  #34 (line in Coconut source)
        groupId: int  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ownerName, groupName, ownerId, groupId,) = _coconut.data_field_getters(4)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    def __new__(cls, ownerName: str="", groupName: str="", ownerId: int=0, groupId: int=0):  #34 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ownerName, groupName, ownerId, groupId))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #34 (line in Coconut source)
        _field_defaults = {"ownerName": __new__.__defaults__[0], "groupName": __new__.__defaults__[1], "ownerId": __new__.__defaults__[2], "groupId": __new__.__defaults__[3]}  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ownerName', 'groupName', 'ownerId', 'groupId'))  #34 (line in Coconut source)

@deriving(Ord, Enum, Bounded)  #40 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Format'))  #41 (line in Coconut source)
class _coconut_union_Format(_coconut.union_base):  #41 (line in Coconut source)
    """
    data Format = V7Format | UstarFormat | GnuFormat
    -- UstarFormat is the one that everything can read
    """  #45 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[V7Format], _coconut.typing.Type[UstarFormat], _coconut.typing.Type[GnuFormat]], ...]]'  #41 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Format]]'  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        _coconut_union_variants = ('V7Format', 'UstarFormat', 'GnuFormat')  #41 (line in Coconut source)
class V7Format(_coconut_union_Format, _coconut.collections.namedtuple("V7Format", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class UstarFormat(_coconut_union_Format, _coconut.collections.namedtuple("UstarFormat", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class GnuFormat(_coconut_union_Format, _coconut.collections.namedtuple("GnuFormat", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)



if TYPE_CHECKING:  #41 (line in Coconut source)
    Format = V7Format | UstarFormat | GnuFormat  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_union_Format.__union_variants__ = (V7Format, UstarFormat, GnuFormat)  #41 (line in Coconut source)
    _coconut_union_Format.__union__ = _coconut_union_Format  #41 (line in Coconut source)
    Format = _coconut_union_Format  #41 (line in Coconut source)

_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #74 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_GenEntryContent: 'GenEntryContent[_coconut.typing.Any, _coconut.typing.Any]'  #51 (line in Coconut source)
class _coconut_union_GenEntryContent(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #51 (line in Coconut source)
    """
    data GenEntryContent content linkTarget
      = NormalFile content FileSize
      | Directory
      | SymbolicLink linkTarget
      | HardLink linkTarget
      | CharacterDevice DevMajor DevMinor
      | BlockDevice DevMajor DevMinor
      | NamedPipe
      | OtherEntryType TypeCode ByteString FileSize
    -- a Functor, over what its links are to
    """  #63 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    if TYPE_CHECKING:  #51 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_GenEntryContent[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #51 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GenEntryContent[_coconut.typing.Any, _coconut.typing.Any]]]'  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        _coconut_union_variants = ('NormalFile', 'Directory', 'SymbolicLink', 'HardLink', 'CharacterDevice', 'BlockDevice', 'NamedPipe', 'OtherEntryType')  #51 (line in Coconut source)

    if TYPE_CHECKING:  #74 (line in Coconut source)
        @_coconut_tco  #74 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[NormalFile[_coconut_typevar_C_0, _coconut_typevar_L_0], Directory[_coconut_typevar_C_0, _coconut_typevar_L_0], SymbolicLink[_coconut_typevar_C_0, _coconut_typevar_L_0], HardLink[_coconut_typevar_C_0, _coconut_typevar_L_0], CharacterDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], BlockDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], NamedPipe[_coconut_typevar_C_0, _coconut_typevar_L_0], OtherEntryType[_coconut_typevar_C_0, _coconut_typevar_L_0]], func: _coconut.typing.Callable[[_coconut_typevar_L_0], _coconut_typevar_M_0]) -> GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_M_0]:  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)

            if _coconut.isinstance(self, SymbolicLink):  #76 (line in Coconut source)
                _coconut_case_target_0 = self.target  #76 (line in Coconut source)
                return SymbolicLink(func(_coconut_case_target_0))  #76 (line in Coconut source)
            if _coconut.isinstance(self, HardLink):  #77 (line in Coconut source)
                _coconut_case_target_1 = self.target  #77 (line in Coconut source)
                return HardLink(func(_coconut_case_target_1))  #77 (line in Coconut source)
            return T.cast(T.Any, self)  #78 (line in Coconut source)


    else:  #74 (line in Coconut source)
        @_coconut_tco  #74 (line in Coconut source)
        @_coconut_match_params('0 self, func')  #75 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #74 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #74 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
            if not _coconut_match_check_0:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #76 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #76 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, SymbolicLink):  #76 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, SymbolicLink, 'SymbolicLink', 1, data=False)  #76 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #76 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #76 (line in Coconut source)
                            _coconut_match_set_name_target = _coconut_match_temp_2[0]  #76 (line in Coconut source)
                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                _coconut_match_check_0 = True  #76 (line in Coconut source)
                if _coconut_match_check_0:  #76 (line in Coconut source)
                    target = _coconut_match_set_name_target  #76 (line in Coconut source)
                    func = _coconut_match_set_name_func  #76 (line in Coconut source)

                    return SymbolicLink(func(target))  #76 (line in Coconut source)

            if not _coconut_match_check_0:  #77 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #77 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, HardLink):  #77 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, HardLink, 'HardLink', 1, data=False)  #77 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #77 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_target = _coconut_match_temp_5[0]  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_0 = True  #77 (line in Coconut source)
                if _coconut_match_check_0:  #77 (line in Coconut source)
                    target = _coconut_match_set_name_target  #77 (line in Coconut source)
                    func = _coconut_match_set_name_func  #77 (line in Coconut source)

                    return HardLink(func(target))  #77 (line in Coconut source)

            if not _coconut_match_check_0:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #78 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
                if _coconut_match_check_0:  #78 (line in Coconut source)
                    self = _coconut_match_set_name_self  #78 (line in Coconut source)

                    return _coconut_tail_call_of(T.cast)(T.Any, self)  #78 (line in Coconut source)



            if _coconut_match_check_0 is False:  #74 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[M]:', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #51 (line in Coconut source)
_coconut.class_named(_coconut_py_str('GenEntryContent'))(_coconut_union_GenEntryContent)  #51 (line in Coconut source)
if TYPE_CHECKING:  #64 (line in Coconut source)
    class _coconut_data_fields_NormalFile(_coconut.typing.Tuple['_coconut_typevar_C_0', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #64 (line in Coconut source)
        __match_args__ = ('content', 'size')  #64 (line in Coconut source)
        def __new__(cls, content: '_coconut_typevar_C_0', size: 'int') -> 'NormalFile[_coconut_typevar_C_0, _coconut.typing.Any]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def content(self) -> '_coconut_typevar_C_0':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def size(self) -> 'int':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    class _coconut_data_fields_NormalFile(_coconut.typing.NamedTuple("NormalFile", [("content", '_coconut_typevar_C_0'), ("size", 'int')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #64 (line in Coconut source)
        __slots__ = ()  #64 (line in Coconut source)
class NormalFile(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_NormalFile[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('content', 'size')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        content: _coconut_typevar_C_0  #64 (line in Coconut source)
        size: int  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content, size,) = _coconut.data_field_getters(2)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content', 'size'))  #64 (line in Coconut source)
class Directory(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.collections.namedtuple("Directory", ()), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ()  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)

if TYPE_CHECKING:  #66 (line in Coconut source)
    class _coconut_data_fields_SymbolicLink(_coconut.typing.Tuple['_coconut_typevar_L_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #66 (line in Coconut source)
        __match_args__ = ('target',)  #66 (line in Coconut source)
        def __new__(cls, target: '_coconut_typevar_L_0') -> 'SymbolicLink[_coconut.typing.Any, _coconut_typevar_L_0]':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def target(self) -> '_coconut_typevar_L_0':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    class _coconut_data_fields_SymbolicLink(_coconut.typing.NamedTuple("SymbolicLink", [("target", '_coconut_typevar_L_0')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #66 (line in Coconut source)
        __slots__ = ()  #66 (line in Coconut source)
class SymbolicLink(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_SymbolicLink[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('target',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        target: _coconut_typevar_L_0  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (target,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('target',))  #66 (line in Coconut source)
if TYPE_CHECKING:  #67 (line in Coconut source)
    class _coconut_data_fields_HardLink(_coconut.typing.Tuple['_coconut_typevar_L_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #67 (line in Coconut source)
        __match_args__ = ('target',)  #67 (line in Coconut source)
        def __new__(cls, target: '_coconut_typevar_L_0') -> 'HardLink[_coconut.typing.Any, _coconut_typevar_L_0]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def target(self) -> '_coconut_typevar_L_0':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    class _coconut_data_fields_HardLink(_coconut.typing.NamedTuple("HardLink", [("target", '_coconut_typevar_L_0')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #67 (line in Coconut source)
        __slots__ = ()  #67 (line in Coconut source)
class HardLink(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_HardLink[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('target',)  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        target: _coconut_typevar_L_0  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (target,) = _coconut.data_field_getters(1)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('target',))  #67 (line in Coconut source)
if TYPE_CHECKING:  #68 (line in Coconut source)
    class _coconut_data_fields_CharacterDevice(_coconut.typing.Tuple['int', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #68 (line in Coconut source)
        __match_args__ = ('major', 'minor')  #68 (line in Coconut source)
        def __new__(cls, major: 'int', minor: 'int') -> 'CharacterDevice[_coconut.typing.Any, _coconut.typing.Any]':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def major(self) -> 'int':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def minor(self) -> 'int':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    class _coconut_data_fields_CharacterDevice(_coconut.typing.NamedTuple("CharacterDevice", [("major", 'int'), ("minor", 'int')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #68 (line in Coconut source)
        __slots__ = ()  #68 (line in Coconut source)
class CharacterDevice(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_CharacterDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('major', 'minor')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        major: int  #68 (line in Coconut source)
        minor: int  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (major, minor,) = _coconut.data_field_getters(2)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('major', 'minor'))  #68 (line in Coconut source)
if TYPE_CHECKING:  #69 (line in Coconut source)
    class _coconut_data_fields_BlockDevice(_coconut.typing.Tuple['int', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #69 (line in Coconut source)
        __match_args__ = ('major', 'minor')  #69 (line in Coconut source)
        def __new__(cls, major: 'int', minor: 'int') -> 'BlockDevice[_coconut.typing.Any, _coconut.typing.Any]':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def major(self) -> 'int':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def minor(self) -> 'int':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    class _coconut_data_fields_BlockDevice(_coconut.typing.NamedTuple("BlockDevice", [("major", 'int'), ("minor", 'int')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #69 (line in Coconut source)
        __slots__ = ()  #69 (line in Coconut source)
class BlockDevice(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_BlockDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('major', 'minor')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        major: int  #69 (line in Coconut source)
        minor: int  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (major, minor,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('major', 'minor'))  #69 (line in Coconut source)
class NamedPipe(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.collections.namedtuple("NamedPipe", ()), _coconut.union_variant):  #70 (line in Coconut source)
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

if TYPE_CHECKING:  #71 (line in Coconut source)
    class _coconut_data_fields_OtherEntryType(_coconut.typing.Tuple['str', 'bytes', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #71 (line in Coconut source)
        __match_args__ = ('code', 'content', 'size')  #71 (line in Coconut source)
        def __new__(cls, code: 'str', content: 'bytes', size: 'int') -> 'OtherEntryType[_coconut.typing.Any, _coconut.typing.Any]':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
        @_coconut.property  #71 (line in Coconut source)
        def code(self) -> 'str':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
        @_coconut.property  #71 (line in Coconut source)
        def content(self) -> 'bytes':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
        @_coconut.property  #71 (line in Coconut source)
        def size(self) -> 'int':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    class _coconut_data_fields_OtherEntryType(_coconut.typing.NamedTuple("OtherEntryType", [("code", 'str'), ("content", 'bytes'), ("size", 'int')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #71 (line in Coconut source)
        __slots__ = ()  #71 (line in Coconut source)
class OtherEntryType(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_OtherEntryType[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('code', 'content', 'size')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        code: str  #71 (line in Coconut source)
        content: bytes  #71 (line in Coconut source)
        size: int  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code, content, size,) = _coconut.data_field_getters(3)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code', 'content', 'size'))  #71 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    GenEntryContent = _coconut.typing.Union[NormalFile[_coconut_typevar_C_0, _coconut_typevar_L_0], Directory[_coconut_typevar_C_0, _coconut_typevar_L_0], SymbolicLink[_coconut_typevar_C_0, _coconut_typevar_L_0], HardLink[_coconut_typevar_C_0, _coconut_typevar_L_0], CharacterDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], BlockDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], NamedPipe[_coconut_typevar_C_0, _coconut_typevar_L_0], OtherEntryType[_coconut_typevar_C_0, _coconut_typevar_L_0]]  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _coconut_union_GenEntryContent.__union_variants__ = (NormalFile, Directory, SymbolicLink, HardLink, CharacterDevice, BlockDevice, NamedPipe, OtherEntryType)  #51 (line in Coconut source)
    _coconut_union_GenEntryContent.__union__ = _coconut_union_GenEntryContent  #51 (line in Coconut source)
    GenEntryContent = _coconut_union_GenEntryContent  #51 (line in Coconut source)

_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_L_1 = _coconut.typing.TypeVar("_coconut_typevar_L_1", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #101 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_data_fields_GenEntry(_coconut.typing.Tuple['_coconut_typevar_P_0', 'GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]', 'int', 'Ownership', 'int', 'Format'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_L_1]):  #81 (line in Coconut source)
        __match_args__ = ('entryTarPath', 'entryContent', 'entryPermissions', 'entryOwnership', 'entryTime', 'entryFormat')  #81 (line in Coconut source)
        def __new__(cls,  #81 (line in Coconut source)
            entryTarPath: '_coconut_typevar_P_0',  #82 (line in Coconut source)
            entryContent: 'GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]',  #83 (line in Coconut source)
            entryPermissions: 'int',  #84 (line in Coconut source)
            entryOwnership: 'Ownership',  #85 (line in Coconut source)
            entryTime: 'int',  #86 (line in Coconut source)
            entryFormat: 'Format'):  #87 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def entryTarPath(self) -> '_coconut_typevar_P_0':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def entryContent(self) -> 'GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def entryPermissions(self) -> 'int':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def entryOwnership(self) -> 'Ownership':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def entryTime(self) -> 'int':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def entryFormat(self) -> 'Format':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    class _coconut_data_fields_GenEntry(_coconut.typing.NamedTuple("GenEntry", [("entryTarPath", '_coconut_typevar_P_0'), ("entryContent", 'GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]'), ("entryPermissions", 'int'), ("entryOwnership", 'Ownership'), ("entryTime", 'int'), ("entryFormat", 'Format')]), _coconut.typing.Generic[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_L_1]):  #81 (line in Coconut source)
        __slots__ = ()  #81 (line in Coconut source)
class GenEntry(_coconut_data_fields_GenEntry[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_L_1], _coconut.typing.Generic[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_L_1]):  #81 (line in Coconut source)
    """
    data GenEntry content tarPath linkTarget = Entry
        {entryTarPath :: tarPath, entryContent :: GenEntryContent content linkTarget,
         entryPermissions :: Permissions, entryOwnership :: Ownership,
         entryTime :: EpochTime, entryFormat :: Format}
    -- something in an archive, and a Functor and Bifunctor over its links and
    --  its path. An Entry is one as it's written, whose content is bytes
    """  #96 (line in Coconut source)

    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('entryTarPath', 'entryContent', 'entryPermissions', 'entryOwnership', 'entryTime', 'entryFormat')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        entryTarPath: _coconut_typevar_P_0  #81 (line in Coconut source)
        entryContent: GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]  #81 (line in Coconut source)
        entryPermissions: int  #81 (line in Coconut source)
        entryOwnership: Ownership  #81 (line in Coconut source)
        entryTime: int  #81 (line in Coconut source)
        entryFormat: Format  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entryTarPath, entryContent, entryPermissions, entryOwnership, entryTime, entryFormat,) = _coconut.data_field_getters(6)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    def __new__(cls,  #81 (line in Coconut source)
        entryTarPath: _coconut_typevar_P_0,  #82 (line in Coconut source)
        entryContent: GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1],  #83 (line in Coconut source)
        entryPermissions: int=0o644,  #84 (line in Coconut source)
        entryOwnership: Ownership=Ownership(),  #85 (line in Coconut source)
        entryTime: int=0,  #86 (line in Coconut source)
        entryFormat: Format=UstarFormat()):  #87 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (entryTarPath, entryContent, entryPermissions, entryOwnership, entryTime, entryFormat))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3]}  #81 (line in Coconut source)
        _field_defaults = {"entryPermissions": __new__.__defaults__[0], "entryOwnership": __new__.__defaults__[1], "entryTime": __new__.__defaults__[2], "entryFormat": __new__.__defaults__[3]}  #81 (line in Coconut source)

    @_coconut_tco  #98 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_L_1], _coconut_typevar_M_1]) -> GenEntry[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_M_1]:  #98 (line in Coconut source)
        return _coconut_tail_call_of(self.__bimap__)(ident, func)  #99 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __bimap__(self, f: _coconut.typing.Callable[[_coconut_typevar_P_0], _coconut_typevar_Q_0], g: _coconut.typing.Callable[[_coconut_typevar_L_1], _coconut_typevar_M_2]) -> GenEntry[_coconut_typevar_C_1, _coconut_typevar_Q_0, _coconut_typevar_M_2]:  #101 (line in Coconut source)
        return _coconut_tail_call_of(T.cast)(  #102 (line in Coconut source)
            T.Any,  #103 (line in Coconut source)
            self._replace(  #104 (line in Coconut source)
                entryTarPath=f(self.entryTarPath),  #105 (line in Coconut source)
                entryContent=self.entryContent.__fmap__(g)))  #106 (line in Coconut source)


# Paths:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entryTarPath', 'entryContent', 'entryPermissions', 'entryOwnership', 'entryTime', 'entryFormat'))  #102 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def _encoded(path: str) -> bytes:  #114 (line in Coconut source)
    return _coconut_tail_call_of(path.encode)("utf-8", "surrogateescape")  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #114 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _decoded(path: bytes) -> str:  #117 (line in Coconut source)
    return _coconut_tail_call_of(path.decode)("utf-8", "surrogateescape")  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #117 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _native(path: str) -> str:  #120 (line in Coconut source)
    """A path with /s, with this system's separators."""  #121 (line in Coconut source)
    return _coconut_tail_call_of(path.replace)("/", _os.sep)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_native)  #120 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _posix(path: str) -> str:  #125 (line in Coconut source)
    """A path with this system's separators, with /s."""  #126 (line in Coconut source)
    return _coconut_tail_call_of(path.replace)(_os.sep, "/")  #127 (line in Coconut source)


#: fromFilePathToNative :: FilePath -> FilePath
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_posix)  #125 (line in Coconut source)


fromFilePathToNative = _native  #131 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def fromFilePathToWindowsPath(path: str) -> str:  #134 (line in Coconut source)
    """
    fromFilePathToWindowsPath :: FilePath -> FilePath
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(path.replace)("/", "\\")  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFilePathToWindowsPath)  #134 (line in Coconut source)


class TarPath(_coconut.typing.NamedTuple("TarPath", [("name", 'bytes'), ("prefix", 'bytes')])):  #141 (line in Coconut source)
    """
    data TarPath
    -- a path as it's written in an archive, in at most 100 bytes, or 155 more
    --  if they can be divided at a /. Made with toTarPath
    """  #146 (line in Coconut source)

    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ('name', 'prefix')  #141 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        name: bytes  #141 (line in Coconut source)
        prefix: bytes  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, prefix,) = _coconut.data_field_getters(2)  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)
    def __new__(cls, name: bytes, prefix: bytes=b""):  #141 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, prefix))  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #141 (line in Coconut source)
        _field_defaults = {"prefix": __new__.__defaults__[0]}  #141 (line in Coconut source)

    def __repr__(self) -> str:  #148 (line in Coconut source)
        return repr(fromTarPathToPosixPath(self))  #148 (line in Coconut source)


    def __showsPrec__(self, _: int) -> _coconut.typing.Callable[[str], str]:  #150 (line in Coconut source)
        return (_coconut_left_section(_coconut.operator.add, repr(self)))  #150 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'prefix'))  #150 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def fromTarPathToPosixPath(path: TarPath) -> str:  #153 (line in Coconut source)
    """
    fromTarPathToPosixPath :: TarPath -> FilePath
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_decoded)(b"/".join((part for part in (path.prefix, path.name) if part)))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromTarPathToPosixPath)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def fromTarPath(path: TarPath) -> str:  #160 (line in Coconut source)
    """
    fromTarPath :: TarPath -> FilePath
    -- with the separators of the system that this runs on
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(_native)(fromTarPathToPosixPath(path))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromTarPath)  #160 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def fromTarPathToWindowsPath(path: TarPath) -> str:  #168 (line in Coconut source)
    """
    fromTarPathToWindowsPath :: TarPath -> FilePath
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(fromFilePathToWindowsPath)(fromTarPathToPosixPath(path))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromTarPathToWindowsPath)  #168 (line in Coconut source)


class _coconut_union_ToTarPathResult(_coconut.union_base):  #175 (line in Coconut source)
    """
    data ToTarPathResult = FileNameEmpty | FileNameOK TarPath | FileNameTooLong TarPath
    -- FileNameTooLong has as much of the name as there's room for
    """  #179 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    if TYPE_CHECKING:  #175 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FileNameEmpty], _coconut.typing.Type[FileNameOK], _coconut.typing.Type[FileNameTooLong]], ...]]'  #175 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ToTarPathResult]]'  #175 (line in Coconut source)
    else:  #175 (line in Coconut source)
        _coconut_union_variants = ('FileNameEmpty', 'FileNameOK', 'FileNameTooLong')  #175 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ToTarPathResult'))(_coconut_union_ToTarPathResult)  #175 (line in Coconut source)
class FileNameEmpty(_coconut_union_ToTarPathResult, _coconut.collections.namedtuple("FileNameEmpty", ()), _coconut.union_variant):  #180 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ()  #180 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)

class FileNameOK(_coconut_union_ToTarPathResult, _coconut.typing.NamedTuple("FileNameOK", [("path", 'TarPath')]), _coconut.union_variant):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('path',)  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        path: TarPath  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #181 (line in Coconut source)
class FileNameTooLong(_coconut_union_ToTarPathResult, _coconut.typing.NamedTuple("FileNameTooLong", [("path", 'TarPath')]), _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('path',)  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        path: TarPath  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #182 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    ToTarPathResult = FileNameEmpty | FileNameOK | FileNameTooLong  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    _coconut_union_ToTarPathResult.__union_variants__ = (FileNameEmpty, FileNameOK, FileNameTooLong)  #175 (line in Coconut source)
    _coconut_union_ToTarPathResult.__union__ = _coconut_union_ToTarPathResult  #175 (line in Coconut source)
    ToTarPathResult = _coconut_union_ToTarPathResult  #175 (line in Coconut source)

def _divided(path: bytes) -> _coconut.typing.Optional[TarPath]:  #185 (line in Coconut source)
    """path in two, at the first / that leaves a short enough name."""  #186 (line in Coconut source)
    ends = (i for i, c in enumerate(path) if c == 0x2F and 0 < i < len(path) - 1)  #187 (line in Coconut source)
    end = next((i for i in ends if len(path) - i - 1 <= 100), None)  #188 (line in Coconut source)
    return TarPath(path[end + 1:], path[:end]) if end is not None and end <= 155 else None  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divided)  #185 (line in Coconut source)


def toTarPath_(path: str) -> ToTarPathResult:  #192 (line in Coconut source)
    """
    toTarPath' :: FilePath -> ToTarPathResult
    -- a directory's path should end in a separator
    """  #196 (line in Coconut source)
    whole = _encoded(_posix(path))  #197 (line in Coconut source)
    if not whole:  #198 (line in Coconut source)
        return FileNameEmpty()  #199 (line in Coconut source)
    if len(whole) <= 100:  #200 (line in Coconut source)
        return FileNameOK(TarPath(whole))  #201 (line in Coconut source)
    divided = _divided(whole)  #202 (line in Coconut source)
    return FileNameTooLong(TarPath(whole[:100])) if divided is None else FileNameOK(divided)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTarPath_)  #192 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def toTarPath(isDir: bool, path: str) -> Either[str, TarPath]:  #206 (line in Coconut source)
    """
    toTarPath :: Bool -> FilePath -> Either String TarPath
    -- True if it's a directory's, whose name has to end in a separator
    """  #210 (line in Coconut source)
    whole = path + _os.sep if isDir and not path.endswith(("/", _os.sep)) else path  #211 (line in Coconut source)
    _coconut_case_match_to_0 = toTarPath_(whole)  #212 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #213 (line in Coconut source)
    if TYPE_CHECKING:  #213 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #213 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, FileNameEmpty):  #213 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is FileNameEmpty and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, FileNameEmpty, 'FileNameEmpty', 0)  #213 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #213 (line in Coconut source)
            _coconut_case_match_check_0 = True  #213 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #213 (line in Coconut source)
        return _coconut_tail_call_of(Left)("File name empty")  #213 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #214 (line in Coconut source)
        if TYPE_CHECKING:  #214 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #214 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_sentinel  #214 (line in Coconut source)
            found = _coconut_sentinel  #214 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FileNameOK):  #214 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is FileNameOK and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, FileNameOK, 'FileNameOK', 1)  #214 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #214 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_7[0]  #214 (line in Coconut source)
                _coconut_case_match_check_0 = True  #214 (line in Coconut source)
        if _coconut_case_match_check_0:  #214 (line in Coconut source)
            found = _coconut_match_set_name_found  #214 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #214 (line in Coconut source)
            return _coconut_tail_call_of(Right)(found)  #214 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #215 (line in Coconut source)
        if TYPE_CHECKING:  #215 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #215 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FileNameTooLong):  #215 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is FileNameTooLong and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, FileNameTooLong, 'FileNameTooLong', 1)  #215 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #215 (line in Coconut source)
                _coconut_case_match_check_0 = True  #215 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #215 (line in Coconut source)
            return _coconut_tail_call_of(Left)("File name too long: " + whole)  #215 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #212 (line in Coconut source)
        if TYPE_CHECKING:  #212 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #212 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, FileNameEmpty) or _coconut.isinstance(_coconut_case_match_to_0, FileNameOK) or _coconut.isinstance(_coconut_case_match_to_0, FileNameTooLong):  #212 (line in Coconut source)
                _coconut.match_already_handled()  #212 (line in Coconut source)
            else:  #212 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #212 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #212 (line in Coconut source)

    raise _coconut_MatchError('return match toTarPath_(whole):', _coconut_case_match_to_0)  #212 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTarPath)  #206 (line in Coconut source)


class LinkTarget(_coconut.typing.NamedTuple("LinkTarget", [("target", 'bytes')])):  #218 (line in Coconut source)
    """
    data LinkTarget
    -- what a link is to, in at most 100 bytes. Made with toLinkTarget
    """  #222 (line in Coconut source)


    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('target',)  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        target: bytes  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (target,) = _coconut.data_field_getters(1)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('target',))  #218 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def toLinkTarget(path: str) -> Maybe[LinkTarget]:  #225 (line in Coconut source)
    """
    toLinkTarget :: FilePath -> Maybe LinkTarget
    -- Nothing if it's absolute or too long
    """  #229 (line in Coconut source)
    if _os.path.isabs(path) or len(_encoded(path)) > 100:  #232 (line in Coconut source)
        return nothing  #231 (line in Coconut source)
    return _coconut_tail_call_of(Just)(LinkTarget(_encoded(_posix(path))))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLinkTarget)  #225 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def fromLinkTargetToPosixPath(link: LinkTarget) -> str:  #237 (line in Coconut source)
    """
    fromLinkTargetToPosixPath :: LinkTarget -> FilePath
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(_decoded)(link.target)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLinkTargetToPosixPath)  #237 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def fromLinkTarget(link: LinkTarget) -> str:  #244 (line in Coconut source)
    """
    fromLinkTarget :: LinkTarget -> FilePath
    -- with the separators of the system that this runs on
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(_native)(fromLinkTargetToPosixPath(link))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLinkTarget)  #244 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def fromLinkTargetToWindowsPath(link: LinkTarget) -> str:  #252 (line in Coconut source)
    """
    fromLinkTargetToWindowsPath :: LinkTarget -> FilePath
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(fromFilePathToWindowsPath)(fromLinkTargetToPosixPath(link))  #256 (line in Coconut source)


#: type EntryContent = GenEntryContent ByteString LinkTarget
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLinkTargetToWindowsPath)  #252 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    EntryContent = _coconut.TypeAliasType("EntryContent", 'GenEntryContent[bytes, LinkTarget]')  # type: _coconut.typing.TypeAlias  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    EntryContent = _coconut_type_alias('EntryContent', 'GenEntryContent[bytes, LinkTarget]', _coconut.globals())  #260 (line in Coconut source)


#: type Entry = GenEntry ByteString TarPath LinkTarget
if TYPE_CHECKING:  #263 (line in Coconut source)
    Entry = _coconut.TypeAliasType("Entry", 'GenEntry[bytes, TarPath, LinkTarget]')  # type: _coconut.typing.TypeAlias  #263 (line in Coconut source)
else:  #263 (line in Coconut source)
    Entry = _coconut_type_alias('Entry', 'GenEntry[bytes, TarPath, LinkTarget]', _coconut.globals())  #263 (line in Coconut source)



@_coconut_tco  #266 (line in Coconut source)
def entryPath(entry: GenEntry[T.Any, TarPath, T.Any]) -> str:  #266 (line in Coconut source)
    """
    entryPath :: GenEntry content TarPath linkTarget -> FilePath
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(fromTarPath)(entry.entryTarPath)  #270 (line in Coconut source)


# Making entries:

#: ordinaryFilePermissions, symbolicLinkPermission, executableFilePermissions, directoryPermissions :: Permissions
if not TYPE_CHECKING: _coconut_lazy_annotate_def(entryPath)  #266 (line in Coconut source)


ordinaryFilePermissions = 0o644  #276 (line in Coconut source)
symbolicLinkPermission = 0o777  #277 (line in Coconut source)
executableFilePermissions = 0o755  #278 (line in Coconut source)
directoryPermissions = 0o755  #279 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    def _permissions(content: GenEntryContent[T.Any, T.Any]) -> int:  #282 (line in Coconut source)
        """What the permissions of new content are."""  #282 (line in Coconut source)

        if _coconut.isinstance(content, Directory):  #285 (line in Coconut source)
            return directoryPermissions  #285 (line in Coconut source)
        if _coconut.isinstance(content, SymbolicLink):  #286 (line in Coconut source)
            return symbolicLinkPermission  #286 (line in Coconut source)
        return ordinaryFilePermissions  #287 (line in Coconut source)


else:  #282 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'GenEntryContent[T.Any, T.Any]', "return": 'int'})  #282 (line in Coconut source)
    def _permissions(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)
        """What the permissions of new content are."""  #282 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        if not _coconut_match_check_1:  #285 (line in Coconut source)
            if _coconut_match_args_len == 1:  #285 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #285 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Directory):  #285 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Directory and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, Directory, 'Directory', 0)  #285 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_1 = True  #285 (line in Coconut source)
            if _coconut_match_check_1:  #285 (line in Coconut source)

                return directoryPermissions  #285 (line in Coconut source)

        if not _coconut_match_check_1:  #286 (line in Coconut source)
            if _coconut_match_args_len == 1:  #286 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #286 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, SymbolicLink):  #286 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is SymbolicLink and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, SymbolicLink, 'SymbolicLink', 1)  #286 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_1 = True  #286 (line in Coconut source)
            if _coconut_match_check_1:  #286 (line in Coconut source)

                return symbolicLinkPermission  #286 (line in Coconut source)

        if not _coconut_match_check_1:  #287 (line in Coconut source)
            if _coconut_match_args_len == 1:  #287 (line in Coconut source)
                if not _coconut_match_kwargs:  #287 (line in Coconut source)
                    _coconut_match_check_1 = True  #287 (line in Coconut source)
            if _coconut_match_check_1:  #287 (line in Coconut source)

                return ordinaryFilePermissions  #287 (line in Coconut source)



        if _coconut_match_check_1 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _permissions:', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #290 (line in Coconut source)
_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #290 (line in Coconut source)
_coconut_typevar_L_2 = _coconut.typing.TypeVar("_coconut_typevar_L_2", infer_variance=True)  #290 (line in Coconut source)

def simpleEntry(path: _coconut_typevar_P_1, content: GenEntryContent[_coconut_typevar_C_2, _coconut_typevar_L_2]) -> GenEntry[_coconut_typevar_C_2, _coconut_typevar_P_1, _coconut_typevar_L_2]:  #290 (line in Coconut source)
    """
    simpleEntry :: tarPath -> GenEntryContent content linkTarget -> GenEntry content tarPath linkTarget
    -- with the usual permissions, no owner, and no time
    """  #294 (line in Coconut source)
    return GenEntry(path, content, _permissions(content))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleEntry)  #290 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #298 (line in Coconut source)
def fileEntry(path: _coconut_typevar_P_2, content: bytes) -> GenEntry[bytes, _coconut_typevar_P_2, T.Any]:  #298 (line in Coconut source)
    """
    fileEntry :: tarPath -> ByteString -> GenEntry ByteString tarPath linkTarget
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(simpleEntry)(path, NormalFile(content, len(content)))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileEntry)  #298 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #305 (line in Coconut source)
_coconut_typevar_L_3 = _coconut.typing.TypeVar("_coconut_typevar_L_3", infer_variance=True)  #305 (line in Coconut source)

@_coconut_tco  #305 (line in Coconut source)
def symlinkEntry(path: _coconut_typevar_P_3, target: _coconut_typevar_L_3) -> GenEntry[T.Any, _coconut_typevar_P_3, _coconut_typevar_L_3]:  #305 (line in Coconut source)
    """
    symlinkEntry :: tarPath -> linkTarget -> GenEntry content tarPath linkTarget
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(simpleEntry)(path, SymbolicLink(target))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symlinkEntry)  #305 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #312 (line in Coconut source)

@_coconut_tco  #312 (line in Coconut source)
def directoryEntry(path: _coconut_typevar_P_4) -> GenEntry[T.Any, _coconut_typevar_P_4, T.Any]:  #312 (line in Coconut source)
    """
    directoryEntry :: tarPath -> GenEntry content tarPath linkTarget
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(simpleEntry)(path, Directory())  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(directoryEntry)  #312 (line in Coconut source)


def _long_entry(code: str, path: str) -> GenEntry[T.Any, TarPath, T.Any]:  #319 (line in Coconut source)
    content = _encoded(_posix(path))  #320 (line in Coconut source)
    return GenEntry(  #321 (line in Coconut source)
        TarPath(b"././@LongLink"),  #322 (line in Coconut source)
        OtherEntryType(code, content, len(content)),  #323 (line in Coconut source)
        entryFormat=GnuFormat())  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_long_entry)  #319 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def longLinkEntry(path: str) -> GenEntry[T.Any, TarPath, T.Any]:  #328 (line in Coconut source)
    """
    longLinkEntry :: FilePath -> GenEntry content TarPath linkTarget
    -- an entry with the path of the next one, which GNU's tar reads
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(_long_entry)("L", path)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(longLinkEntry)  #328 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def longSymLinkEntry(target: str) -> GenEntry[T.Any, TarPath, T.Any]:  #336 (line in Coconut source)
    """
    longSymLinkEntry :: FilePath -> GenEntry content TarPath linkTarget
    -- an entry with what the next one is a link to, which GNU's tar reads
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(_long_entry)("K", target)  #341 (line in Coconut source)


# Sequences of entries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(longSymLinkEntry)  #336 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #347 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #347 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #350 (line in Coconut source)
class _Entries(_coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_E_0]):  #347 (line in Coconut source)
    """What GenEntries' types have in common."""  #348 (line in Coconut source)

    @_coconut_tco  #350 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut_typevar_F_0]) -> GenEntries[_coconut_typevar_X_0, _coconut_typevar_F_0]:  #350 (line in Coconut source)
        return _coconut_tail_call_of(_with_end)(lambda: Done(), _coconut_forward_compose(func, Fail), self)  #351 (line in Coconut source)


    @_coconut_tco  #353 (line in Coconut source)
    def __mappend__(self, other: GenEntries[_coconut_typevar_X_0, _coconut_typevar_E_0]) -> GenEntries[_coconut_typevar_X_0, _coconut_typevar_E_0]:  #353 (line in Coconut source)
        return _coconut_tail_call_of(_with_end)(lambda: other, Fail, self)  #354 (line in Coconut source)


    @staticmethod  #356 (line in Coconut source)
    def __mempty__() -> T.Any:  #357 (line in Coconut source)
        return Done()  #357 (line in Coconut source)


    def __iter__(self) -> T.Iterator[_coconut_typevar_X_0]:  #359 (line in Coconut source)
        return iter(unfold(_each_entry, const(self)))  #359 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #361 (line in Coconut source)
        return (isinstance)(other, _Entries) and _as_list(self) == _as_list(other)  #362 (line in Coconut source)


    def __hash__(self) -> int:  #364 (line in Coconut source)
        return hash(tuple(_as_list(self)))  #364 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #364 (line in Coconut source)

_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #367 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #367 (line in Coconut source)
class Next(_Entries[_coconut_typevar_X_1, _coconut_typevar_E_1], _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_E_1]):  #367 (line in Coconut source)
    """Next :: GenEntry content tarPath linkTarget -> (() -> GenEntries content tarPath linkTarget e) -> GenEntries content tarPath linkTarget e"""  #368 (line in Coconut source)

    __match_args__ = ("entry", "rest")  #370 (line in Coconut source)

    def __init__(self, entry: _coconut_typevar_X_1, rest: _coconut.typing.Callable[[], GenEntries[_coconut_typevar_X_1, _coconut_typevar_E_1]]) -> None:  #372 (line in Coconut source)
        self.entry: _coconut_typevar_X_1 = entry  #373 (line in Coconut source)
        self.rest: _coconut.typing.Callable[[], GenEntries[_coconut_typevar_X_1, _coconut_typevar_E_1]] = rest  #374 (line in Coconut source)


    def __repr__(self) -> str:  #376 (line in Coconut source)
        return f"Next({self.entry!r}, ...)"  #376 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #376 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #376 (line in Coconut source)

_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #379 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #379 (line in Coconut source)
class Done(_Entries[_coconut_typevar_X_2, _coconut_typevar_E_2], _coconut.typing.Generic[_coconut_typevar_X_2, _coconut_typevar_E_2]):  #379 (line in Coconut source)
    """Done :: GenEntries content tarPath linkTarget e"""  #380 (line in Coconut source)

    __match_args__ = ()  #382 (line in Coconut source)

    def __repr__(self) -> str:  #384 (line in Coconut source)
        return "Done()"  #384 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #384 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #384 (line in Coconut source)

_coconut_typevar_X_3 = _coconut.typing.TypeVar("_coconut_typevar_X_3", infer_variance=True)  #387 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #387 (line in Coconut source)
class Fail(_Entries[_coconut_typevar_X_3, _coconut_typevar_E_3], _coconut.typing.Generic[_coconut_typevar_X_3, _coconut_typevar_E_3]):  #387 (line in Coconut source)
    """Fail :: e -> GenEntries content tarPath linkTarget e"""  #388 (line in Coconut source)

    __match_args__ = ("error",)  #390 (line in Coconut source)

    def __init__(self, error: _coconut_typevar_E_3) -> None:  #392 (line in Coconut source)
        self.error: _coconut_typevar_E_3 = error  #393 (line in Coconut source)


    def __repr__(self) -> str:  #395 (line in Coconut source)
        return f"Fail({self.error!r})"  #395 (line in Coconut source)


#: data GenEntries content tarPath linkTarget e
#:   = Next (GenEntry content tarPath linkTarget) (GenEntries content tarPath linkTarget e)
#:   | Done
#:   | Fail e
#: -- a lazy list of entries, that can end with an error. Here X is the type of
#: --  its entries, and what comes after one is a function of nothing, so that
#: --  an archive can be read as it's used. A for loop or a comprehension goes
#: --  over the entries, and raises the error; it's a Functor over the error,
#: --  and a Monoid

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #395 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #395 (line in Coconut source)

_coconut_typevar_X_4 = _coconut.typing.TypeVar("_coconut_typevar_X_4", infer_variance=True)  #407 (line in Coconut source)
_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #407 (line in Coconut source)
if TYPE_CHECKING:  #407 (line in Coconut source)
    GenEntries = _coconut.TypeAliasType("GenEntries", '_coconut.typing.Union[Next[_coconut_typevar_X_4, _coconut_typevar_E_4], Done[_coconut_typevar_X_4, _coconut_typevar_E_4], Fail[_coconut_typevar_X_4, _coconut_typevar_E_4]]', type_params=(_coconut_typevar_X_4, _coconut_typevar_E_4,))  # type: _coconut.typing.TypeAlias  #407 (line in Coconut source)
else:  #407 (line in Coconut source)
    GenEntries = _coconut_type_alias('GenEntries', '_coconut.typing.Union[Next[_coconut_typevar_X_4, _coconut_typevar_E_4], Done[_coconut_typevar_X_4, _coconut_typevar_E_4], Fail[_coconut_typevar_X_4, _coconut_typevar_E_4]]', _coconut.globals(), None, None, (_coconut_typevar_X_4, _coconut_typevar_E_4,))  #407 (line in Coconut source)



if TYPE_CHECKING:  #410 (line in Coconut source)
    @_coconut_tco  #410 (line in Coconut source)
    def _exception_in(error: T.Any) -> BaseException:  #410 (line in Coconut source)
        """What to raise for an error, which may be in an Either."""  #410 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #413 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
        if _coconut.isinstance(error, Left):  #413 (line in Coconut source)
            _coconut_case_e_0 = _coconut.fields_of(Left)(error)[0]  #413 (line in Coconut source)
            return _exception_in(_coconut_case_e_0)  #413 (line in Coconut source)
        if _coconut.isinstance(error, Right):  #414 (line in Coconut source)
            _coconut_case_e_1 = _coconut.fields_of(Right)(error)[0]  #414 (line in Coconut source)
            return _exception_in(_coconut_case_e_1)  #414 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(BaseException, _coconut.typing.cast(BaseException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #415 (line in Coconut source)
        if _coconut.is_instance(error, _coconut_case_instance_0):  #415 (line in Coconut source)
            _coconut_case_e_2 = error  #415 (line in Coconut source)
            return _coconut_case_e_2  #415 (line in Coconut source)
        _coconut_case_e_3 = error  #416 (line in Coconut source)
        return ValueError(_coconut_case_e_3)  #416 (line in Coconut source)


else:  #410 (line in Coconut source)
    @_coconut_tco  #410 (line in Coconut source)
    @_coconut_match_params('1 error', {"error": 'T.Any', "return": 'BaseException'})  #411 (line in Coconut source)
    def _exception_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #410 (line in Coconut source)
        """What to raise for an error, which may be in an Either."""  #410 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #410 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #410 (line in Coconut source)
        while True:  #410 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #410 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #410 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #410 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #410 (line in Coconut source)
            if not _coconut_match_check_2:  #413 (line in Coconut source)
                if _coconut_match_args_len == 1:  #413 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #413 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Left):  #413 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  # type: _coconut_matched_fields  #413 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #413 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_14[0]  #413 (line in Coconut source)
                            if not _coconut_match_kwargs:  #413 (line in Coconut source)
                                _coconut_match_check_2 = True  #413 (line in Coconut source)
                if _coconut_match_check_2:  #413 (line in Coconut source)
                    e = _coconut_match_set_name_e  #413 (line in Coconut source)

                    try:  #413 (line in Coconut source)
                        _coconut_tre_check_0 = _exception_in is _coconut_recursive_func_0  #413 (line in Coconut source)
                    except _coconut.NameError:  #413 (line in Coconut source)
                        _coconut_tre_check_0 = False  #413 (line in Coconut source)
                    if _coconut_tre_check_0:  #413 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(e)  #413 (line in Coconut source)
                        continue  #413 (line in Coconut source)
                    else:  #413 (line in Coconut source)
                        return _coconut_tail_call_of(_exception_in)(e)  #413 (line in Coconut source)


            if not _coconut_match_check_2:  #414 (line in Coconut source)
                if _coconut_match_args_len == 1:  #414 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #414 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Right):  #414 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Right, 'Right', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #414 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_16[0]  #414 (line in Coconut source)
                            if not _coconut_match_kwargs:  #414 (line in Coconut source)
                                _coconut_match_check_2 = True  #414 (line in Coconut source)
                if _coconut_match_check_2:  #414 (line in Coconut source)
                    e = _coconut_match_set_name_e  #414 (line in Coconut source)

                    try:  #414 (line in Coconut source)
                        _coconut_tre_check_0 = _exception_in is _coconut_recursive_func_0  #414 (line in Coconut source)
                    except _coconut.NameError:  #414 (line in Coconut source)
                        _coconut_tre_check_0 = False  #414 (line in Coconut source)
                    if _coconut_tre_check_0:  #414 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(e)  #414 (line in Coconut source)
                        continue  #414 (line in Coconut source)
                    else:  #414 (line in Coconut source)
                        return _coconut_tail_call_of(_exception_in)(e)  #414 (line in Coconut source)


            if not _coconut_match_check_2:  #415 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #415 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #415 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #415 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, BaseException):  #415 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_17  #415 (line in Coconut source)
                        if not _coconut_match_kwargs:  #415 (line in Coconut source)
                            _coconut_match_check_2 = True  #415 (line in Coconut source)
                if _coconut_match_check_2:  #415 (line in Coconut source)
                    e = _coconut_match_set_name_e  #415 (line in Coconut source)

                    return e  #415 (line in Coconut source)

            if not _coconut_match_check_2:  #416 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #416 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #416 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #416 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_18  #416 (line in Coconut source)
                    if not _coconut_match_kwargs:  #416 (line in Coconut source)
                        _coconut_match_check_2 = True  #416 (line in Coconut source)
                if _coconut_match_check_2:  #416 (line in Coconut source)
                    e = _coconut_match_set_name_e  #416 (line in Coconut source)

                    return _coconut_tail_call_of(ValueError)(e)  #416 (line in Coconut source)



            if _coconut_match_check_2 is False:  #410 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _exception_in:', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
            return None  #410 (line in Coconut source)

    _coconut_recursive_func_0 = _exception_in  #410 (line in Coconut source)



def _each_entry(state: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #419 (line in Coconut source)
    _coconut_case_match_to_1 = state()  #420 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #421 (line in Coconut source)
    if TYPE_CHECKING:  #421 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #421 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut_sentinel  #421 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #421 (line in Coconut source)
        entry = _coconut_sentinel  #421 (line in Coconut source)
        rest = _coconut_sentinel  #421 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Next):  #421 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_1, Next, 'Next', 2)  # type: _coconut_matched_fields  #421 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #421 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_19[0]  #421 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_19[1]  #421 (line in Coconut source)
            _coconut_case_match_check_1 = True  #421 (line in Coconut source)
    if _coconut_case_match_check_1:  #421 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #421 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #421 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #421 (line in Coconut source)
        return (entry, rest)  #422 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #423 (line in Coconut source)
        if TYPE_CHECKING:  #423 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #423 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #423 (line in Coconut source)
            error = _coconut_sentinel  #423 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Fail):  #423 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_1, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #423 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #423 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_20[0]  #423 (line in Coconut source)
                _coconut_case_match_check_1 = True  #423 (line in Coconut source)
        if _coconut_case_match_check_1:  #423 (line in Coconut source)
            error = _coconut_match_set_name_error  #423 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #423 (line in Coconut source)
            raise _exception_in(error)  #424 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #425 (line in Coconut source)
        return None  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_entry)  #419 (line in Coconut source)


def _each_item(state: T.Any) -> T.Any:  #429 (line in Coconut source)
    if state is None:  #430 (line in Coconut source)
        return None  #431 (line in Coconut source)
    _coconut_case_match_to_2 = state()  #432 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #433 (line in Coconut source)
    if TYPE_CHECKING:  #433 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #433 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut_sentinel  #433 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #433 (line in Coconut source)
        entry = _coconut_sentinel  #433 (line in Coconut source)
        rest = _coconut_sentinel  #433 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Next):  #433 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_2, Next, 'Next', 2)  # type: _coconut_matched_fields  #433 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #433 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_21[0]  #433 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_21[1]  #433 (line in Coconut source)
            _coconut_case_match_check_2 = True  #433 (line in Coconut source)
    if _coconut_case_match_check_2:  #433 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #433 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #433 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #433 (line in Coconut source)
        return (entry, rest)  #434 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #435 (line in Coconut source)
        if TYPE_CHECKING:  #435 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #435 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #435 (line in Coconut source)
            error = _coconut_sentinel  #435 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Fail):  #435 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_2, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #435 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #435 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_22[0]  #435 (line in Coconut source)
                _coconut_case_match_check_2 = True  #435 (line in Coconut source)
        if _coconut_case_match_check_2:  #435 (line in Coconut source)
            error = _coconut_match_set_name_error  #435 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #435 (line in Coconut source)
            return ((Fail, error), None)  #436 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #437 (line in Coconut source)
        return None  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_item)  #429 (line in Coconut source)


def _as_list(entries: T.Any) -> T.List[T.Any]:  #441 (line in Coconut source)
    """The entries, and then the error, if that's how they end."""  #442 (line in Coconut source)
    return list(unfold(_each_item, const(entries)))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_list)  #441 (line in Coconut source)


def _next(entry: T.Any, rest: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #446 (line in Coconut source)
    """Next, whose rest is only found once."""  #447 (line in Coconut source)
    return Next(entry, memoize(1)(rest))  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #446 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def _with_end(done: _coconut.typing.Callable[[], T.Any], failed: _coconut.typing.Callable[[T.Any], T.Any], entries: T.Any) -> T.Any:  #451 (line in Coconut source)
    """The entries, but with something else at the end."""  #452 (line in Coconut source)
    _coconut_case_match_to_3 = entries  #453 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #454 (line in Coconut source)
    if TYPE_CHECKING:  #454 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #454 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut_sentinel  #454 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #454 (line in Coconut source)
        entry = _coconut_sentinel  #454 (line in Coconut source)
        rest = _coconut_sentinel  #454 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Next):  #454 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_3, Next, 'Next', 2)  # type: _coconut_matched_fields  #454 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #454 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_23[0]  #454 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_23[1]  #454 (line in Coconut source)
            _coconut_case_match_check_3 = True  #454 (line in Coconut source)
    if _coconut_case_match_check_3:  #454 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #454 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #454 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #454 (line in Coconut source)
        return _coconut_tail_call_of(_next)(entry, lambda: _with_end(done, failed, rest()))  #454 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #455 (line in Coconut source)
        if TYPE_CHECKING:  #455 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #455 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #455 (line in Coconut source)
            error = _coconut_sentinel  #455 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Fail):  #455 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_3, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #455 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #455 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_24[0]  #455 (line in Coconut source)
                _coconut_case_match_check_3 = True  #455 (line in Coconut source)
        if _coconut_case_match_check_3:  #455 (line in Coconut source)
            error = _coconut_match_set_name_error  #455 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #455 (line in Coconut source)
            return _coconut_tail_call_of(failed)(error)  #455 (line in Coconut source)
    return _coconut_tail_call_of(done)()  #456 (line in Coconut source)


#: type Entries e = GenEntries ByteString TarPath LinkTarget e
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_end)  #451 (line in Coconut source)


_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #460 (line in Coconut source)
if TYPE_CHECKING:  #460 (line in Coconut source)
    Entries = _coconut.TypeAliasType("Entries", 'GenEntries[Entry, _coconut_typevar_E_5]', type_params=(_coconut_typevar_E_5,))  # type: _coconut.typing.TypeAlias  #460 (line in Coconut source)
else:  #460 (line in Coconut source)
    Entries = _coconut_type_alias('Entries', 'GenEntries[Entry, _coconut_typevar_E_5]', _coconut.globals(), None, None, (_coconut_typevar_E_5,))  #460 (line in Coconut source)



_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #463 (line in Coconut source)
_coconut_typevar_X_5 = _coconut.typing.TypeVar("_coconut_typevar_X_5", infer_variance=True)  #463 (line in Coconut source)
_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #463 (line in Coconut source)

@_coconut_tco  #463 (line in Coconut source)
def unfoldEntries(func: _coconut.typing.Callable[[_coconut_typevar_S_0], Either[_coconut_typevar_E_6, Maybe[(_coconut.typing.Tuple[_coconut_typevar_X_5, _coconut_typevar_S_0])]]], x: _coconut_typevar_S_0) -> GenEntries[_coconut_typevar_X_5, _coconut_typevar_E_6]:  #463 (line in Coconut source)
    """
    unfoldEntries :: (a -> Either e (Maybe (GenEntry content tarPath linkTarget, a))) -> a -> GenEntries content tarPath linkTarget e
    -- func is called again as each entry is needed
    """  #467 (line in Coconut source)
    _coconut_case_match_to_4 = func(x)  #468 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #469 (line in Coconut source)
    if TYPE_CHECKING:  #469 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #469 (line in Coconut source)
        _coconut_match_set_name_error = _coconut_sentinel  #469 (line in Coconut source)
        error = _coconut_sentinel  #469 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Left):  #469 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #469 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #469 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_match_temp_25[0]  #469 (line in Coconut source)
            _coconut_case_match_check_4 = True  #469 (line in Coconut source)
    if _coconut_case_match_check_4:  #469 (line in Coconut source)
        error = _coconut_match_set_name_error  #469 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #469 (line in Coconut source)
        return Fail(error)  #469 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #470 (line in Coconut source)
        if TYPE_CHECKING:  #470 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #470 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_sentinel  #470 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #470 (line in Coconut source)
            entry = _coconut_sentinel  #470 (line in Coconut source)
            y = _coconut_sentinel  #470 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Right):  #470 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #470 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #470 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_temp_26[0]  #470 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Just):  #470 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Just, 'Just', 1)  # type: _coconut_matched_fields  #470 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #470 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28[0]  #470 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2):  #470 (line in Coconut source)
                            _coconut_match_set_name_entry = _coconut_match_temp_29[0]  #470 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_29[1]  #470 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #470 (line in Coconut source)
        if _coconut_case_match_check_4:  #470 (line in Coconut source)
            entry = _coconut_match_set_name_entry  #470 (line in Coconut source)
            y = _coconut_match_set_name_y  #470 (line in Coconut source)
        if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #470 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right(Just((entry, y))) = _next(entry, () => unfoldEntries(func, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #470 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #470 (line in Coconut source)
            return _coconut_tail_call_of(_next)(entry, lambda: unfoldEntries(func, y))  #470 (line in Coconut source)
    return Done()  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldEntries)  #463 (line in Coconut source)


_coconut_typevar_X_6 = _coconut.typing.TypeVar("_coconut_typevar_X_6", infer_variance=True)  #474 (line in Coconut source)
_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #474 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #474 (line in Coconut source)

@_coconut_tco  #474 (line in Coconut source)
def foldEntries(next_: _coconut.typing.Callable[[_coconut_typevar_X_6, _coconut_typevar_R_0], _coconut_typevar_R_0], done: _coconut_typevar_R_0, fail: _coconut.typing.Callable[[_coconut_typevar_E_7], _coconut_typevar_R_0], entries: GenEntries[_coconut_typevar_X_6, _coconut_typevar_E_7]) -> _coconut_typevar_R_0:  #474 (line in Coconut source)
    """
    foldEntries :: (GenEntry content tarPath linkTarget -> a -> a) -> a -> (e -> a) -> GenEntries content tarPath linkTarget e -> a
    -- from the last entry to the first
    """  #478 (line in Coconut source)
    _coconut_case_match_to_5 = foldlEntries(lambda seen, entry: (entry, seen), T.cast(T.Any, None), entries)  #479 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #480 (line in Coconut source)
    if TYPE_CHECKING:  #480 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #480 (line in Coconut source)
        _coconut_match_set_name_error = _coconut_sentinel  #480 (line in Coconut source)
        _coconut_match_set_name_seen = _coconut_sentinel  #480 (line in Coconut source)
        error = _coconut_sentinel  #480 (line in Coconut source)
        seen = _coconut_sentinel  #480 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Left):  #480 (line in Coconut source)
        _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #480 (line in Coconut source)
        if _coconut_match_temp_30 is not None:  #480 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_temp_30[0]  #480 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2):  #480 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_31[0]  #480 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_31[1]  #480 (line in Coconut source)
                _coconut_case_match_check_5 = True  #480 (line in Coconut source)
    if _coconut_case_match_check_5:  #480 (line in Coconut source)
        error = _coconut_match_set_name_error  #480 (line in Coconut source)
        seen = _coconut_match_set_name_seen  #480 (line in Coconut source)
    if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #480 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((error, seen)) = _unwound(next_, fail(error), seen)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #480 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #480 (line in Coconut source)
        return _coconut_tail_call_of(_unwound)(next_, fail(error), seen)  #480 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #481 (line in Coconut source)
        if TYPE_CHECKING:  #481 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #481 (line in Coconut source)
            _coconut_match_set_name_seen = _coconut_sentinel  #481 (line in Coconut source)
            seen = _coconut_sentinel  #481 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Right):  #481 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #481 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #481 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_32[0]  #481 (line in Coconut source)
                _coconut_case_match_check_5 = True  #481 (line in Coconut source)
        if _coconut_case_match_check_5:  #481 (line in Coconut source)
            seen = _coconut_match_set_name_seen  #481 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #481 (line in Coconut source)
            return _coconut_tail_call_of(_unwound)(next_, done, seen)  #481 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #479 (line in Coconut source)
        if TYPE_CHECKING:  #479 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #479 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #479 (line in Coconut source)
                _coconut.match_already_handled()  #479 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #479 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #479 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Left)(_coconut_case_match_to_5)[0]  #479 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #479 (line in Coconut source)
                    _coconut.match_already_handled()  #479 (line in Coconut source)
                else:  #479 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #479 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #479 (line in Coconut source)
            else:  #479 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #479 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #479 (line in Coconut source)

    raise _coconut_MatchError('match foldlEntries((seen, entry) => (entry, seen), T.cast(T.Any, None), entries):', _coconut_case_match_to_5)  #479 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldEntries)  #474 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def _unwound(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], result: T.Any, seen: T.Any) -> T.Any:  #484 (line in Coconut source)
    while True:  #484 (line in Coconut source)
        if seen is None:  #485 (line in Coconut source)
            return result  #486 (line in Coconut source)
        entry, before = seen  #487 (line in Coconut source)
        try:  #488 (line in Coconut source)
            _coconut_tre_check_0 = _unwound is _coconut_recursive_func_1  #488 (line in Coconut source)
        except _coconut.NameError:  #488 (line in Coconut source)
            _coconut_tre_check_0 = False  #488 (line in Coconut source)
        if _coconut_tre_check_0:  #488 (line in Coconut source)
            (func, result, seen,) = (func, func(entry, result), before,)  #488 (line in Coconut source)
            continue  #488 (line in Coconut source)
        else:  #488 (line in Coconut source)
            return _coconut_tail_call_of(_unwound)(func, func(entry, result), before)  #488 (line in Coconut source)
        return None  #484 (line in Coconut source)


_coconut_recursive_func_1 = _unwound  #484 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwound)  #484 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #491 (line in Coconut source)
_coconut_typevar_X_7 = _coconut.typing.TypeVar("_coconut_typevar_X_7", infer_variance=True)  #491 (line in Coconut source)
_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #491 (line in Coconut source)

@_coconut_tco  #491 (line in Coconut source)
def foldlEntries(func: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_X_7], _coconut_typevar_A_0], x: _coconut_typevar_A_0, entries: GenEntries[_coconut_typevar_X_7, _coconut_typevar_E_8]) -> Either[(_coconut.typing.Tuple[_coconut_typevar_E_8, _coconut_typevar_A_0]), _coconut_typevar_A_0]:  #491 (line in Coconut source)
    """
    foldlEntries :: (a -> GenEntry content tarPath linkTarget -> a) -> a -> GenEntries content tarPath linkTarget e -> Either (e, a) a
    -- from the first entry to the last, with the error if there is one
    """  #495 (line in Coconut source)
    while True:  #491 (line in Coconut source)
        _coconut_case_match_to_6 = entries  #495 (line in Coconut source)
        _coconut_case_match_check_6 = False  # type: _coconut.bool  #497 (line in Coconut source)
        if TYPE_CHECKING:  #497 (line in Coconut source)
            _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #497 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_sentinel  #497 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #497 (line in Coconut source)
            entry = _coconut_sentinel  #497 (line in Coconut source)
            rest = _coconut_sentinel  #497 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Next):  #497 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_6, Next, 'Next', 2)  # type: _coconut_matched_fields  #497 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #497 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_temp_33[0]  #497 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_33[1]  #497 (line in Coconut source)
                _coconut_case_match_check_6 = True  #497 (line in Coconut source)
        if _coconut_case_match_check_6:  #497 (line in Coconut source)
            entry = _coconut_match_set_name_entry  #497 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #497 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #497 (line in Coconut source)
            try:  #498 (line in Coconut source)
                _coconut_tre_check_0 = foldlEntries is _coconut_recursive_func_2  #498 (line in Coconut source)
            except _coconut.NameError:  #498 (line in Coconut source)
                _coconut_tre_check_0 = False  #498 (line in Coconut source)
            if _coconut_tre_check_0:  #498 (line in Coconut source)
                (func, x, entries,) = (func, func(x, entry), rest(),)  #498 (line in Coconut source)
                continue  #498 (line in Coconut source)
            else:  #498 (line in Coconut source)
                return _coconut_tail_call_of(foldlEntries)(func, func(x, entry), rest())  #498 (line in Coconut source)

        if _coconut_case_match_check_6 is False:  #499 (line in Coconut source)
            if TYPE_CHECKING:  #499 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #499 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Done):  #499 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_6, Done, 'Done', 0)  # type: _coconut_matched_fields  #499 (line in Coconut source)
                if _coconut_match_temp_34 is not None:  #499 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #499 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #499 (line in Coconut source)
                return _coconut_tail_call_of(Right)(x)  #500 (line in Coconut source)
        if _coconut_case_match_check_6 is False:  #501 (line in Coconut source)
            if TYPE_CHECKING:  #501 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #501 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_sentinel  #501 (line in Coconut source)
                error = _coconut_sentinel  #501 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Fail):  #501 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_6, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #501 (line in Coconut source)
                if _coconut_match_temp_35 is not None:  #501 (line in Coconut source)
                    _coconut_match_set_name_error = _coconut_match_temp_35[0]  #501 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #501 (line in Coconut source)
            if _coconut_case_match_check_6:  #501 (line in Coconut source)
                error = _coconut_match_set_name_error  #501 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #501 (line in Coconut source)
                return _coconut_tail_call_of(Left)((error, x))  #502 (line in Coconut source)


        if _coconut_case_match_check_6 is False:  #496 (line in Coconut source)
            if TYPE_CHECKING:  #496 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #496 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Next, 2)[0] or Next) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Done, 0)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Fail, 1)[0] or Fail):  #496 (line in Coconut source)
                    _coconut.match_already_handled()  #496 (line in Coconut source)
                else:  #496 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_6)  #496 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_6)  #496 (line in Coconut source)
                try: assert not _coconut.isinstance(entries, (_coconut.unhandled_data_type(Next, 2)[0] or Next, _coconut.unhandled_data_type(Done, 0)[0] or Done, _coconut.unhandled_data_type(Fail, 1)[0] or Fail))  #496 (line in Coconut source)
                finally: pass  #496 (line in Coconut source)
        return None  #491 (line in Coconut source)
_coconut_recursive_func_2 = foldlEntries  #491 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlEntries)  #491 (line in Coconut source)


_coconut_typevar_X_8 = _coconut.typing.TypeVar("_coconut_typevar_X_8", infer_variance=True)  #505 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #505 (line in Coconut source)
_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #505 (line in Coconut source)
_coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #505 (line in Coconut source)

@_coconut_tco  #505 (line in Coconut source)
def mapEntries(func: _coconut.typing.Callable[[_coconut_typevar_X_8], Either[_coconut_typevar_F_1, _coconut_typevar_Y_0]], entries: GenEntries[_coconut_typevar_X_8, _coconut_typevar_E_9]) -> GenEntries[_coconut_typevar_Y_0, Either[_coconut_typevar_E_9, _coconut_typevar_F_1]]:  #505 (line in Coconut source)
    """
    mapEntries :: (GenEntry content tarPath linkTarget -> Either e' (GenEntry content tarPath linkTarget)) -> GenEntries content tarPath linkTarget e -> GenEntries content tarPath linkTarget (Either e e')
    -- which stops at the first entry that func gives an error for
    """  #509 (line in Coconut source)
    _coconut_case_match_to_7 = entries  #510 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #511 (line in Coconut source)
    if TYPE_CHECKING:  #511 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #511 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Done):  #511 (line in Coconut source)
        _coconut_match_temp_36 = _coconut_match_fields(_coconut_case_match_to_7, Done, 'Done', 0)  # type: _coconut_matched_fields  #511 (line in Coconut source)
        if _coconut_match_temp_36 is not None:  #511 (line in Coconut source)
            _coconut_case_match_check_7 = True  #511 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #511 (line in Coconut source)
        return Done()  #511 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #512 (line in Coconut source)
        if TYPE_CHECKING:  #512 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #512 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #512 (line in Coconut source)
            error = _coconut_sentinel  #512 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Fail):  #512 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_fields(_coconut_case_match_to_7, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
            if _coconut_match_temp_37 is not None:  #512 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_37[0]  #512 (line in Coconut source)
                _coconut_case_match_check_7 = True  #512 (line in Coconut source)
        if _coconut_case_match_check_7:  #512 (line in Coconut source)
            error = _coconut_match_set_name_error  #512 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #512 (line in Coconut source)
            return Fail(Left(error))  #512 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #513 (line in Coconut source)
        if TYPE_CHECKING:  #513 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #513 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_sentinel  #513 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #513 (line in Coconut source)
            entry = _coconut_sentinel  #513 (line in Coconut source)
            rest = _coconut_sentinel  #513 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Next):  #513 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_match_fields(_coconut_case_match_to_7, Next, 'Next', 2)  # type: _coconut_matched_fields  #513 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #513 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_temp_38[0]  #513 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_38[1]  #513 (line in Coconut source)
                _coconut_case_match_check_7 = True  #513 (line in Coconut source)
        if _coconut_case_match_check_7:  #513 (line in Coconut source)
            entry = _coconut_match_set_name_entry  #513 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #513 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #513 (line in Coconut source)
            return _coconut_tail_call_of(either)(_coconut_forward_compose(Right, Fail), _coconut_complex_partial(_next, {1: lambda: mapEntries(func, rest())}, 2, ()), func(entry))  #513 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #510 (line in Coconut source)
        if TYPE_CHECKING:  #510 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #510 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Done, 0)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Fail, 1)[0] or Fail) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Next, 2)[0] or Next):  #510 (line in Coconut source)
                _coconut.match_already_handled()  #510 (line in Coconut source)
            else:  #510 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #510 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #510 (line in Coconut source)

    raise _coconut_MatchError('match entries:', _coconut_case_match_to_7)  #510 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEntries)  #505 (line in Coconut source)


_coconut_typevar_X_9 = _coconut.typing.TypeVar("_coconut_typevar_X_9", infer_variance=True)  #516 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #516 (line in Coconut source)
_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #516 (line in Coconut source)

@_coconut_tco  #516 (line in Coconut source)
def mapEntriesNoFail(func: _coconut.typing.Callable[[_coconut_typevar_X_9], _coconut_typevar_Y_1], entries: GenEntries[_coconut_typevar_X_9, _coconut_typevar_E_10]) -> GenEntries[_coconut_typevar_Y_1, _coconut_typevar_E_10]:  #516 (line in Coconut source)
    """
    mapEntriesNoFail :: (GenEntry content tarPath linkTarget -> GenEntry content tarPath linkTarget) -> GenEntries content tarPath linkTarget e -> GenEntries content tarPath linkTarget e
    """  #519 (line in Coconut source)
    _coconut_case_match_to_8 = entries  #520 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #521 (line in Coconut source)
    if TYPE_CHECKING:  #521 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #521 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut_sentinel  #521 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #521 (line in Coconut source)
        entry = _coconut_sentinel  #521 (line in Coconut source)
        rest = _coconut_sentinel  #521 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, Next):  #521 (line in Coconut source)
        _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_8, Next, 'Next', 2)  # type: _coconut_matched_fields  #521 (line in Coconut source)
        if _coconut_match_temp_39 is not None:  #521 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_39[0]  #521 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_39[1]  #521 (line in Coconut source)
            _coconut_case_match_check_8 = True  #521 (line in Coconut source)
    if _coconut_case_match_check_8:  #521 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #521 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #521 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #521 (line in Coconut source)
        return _coconut_tail_call_of(_next)(func(entry), lambda: mapEntriesNoFail(func, rest()))  #521 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #522 (line in Coconut source)
        if TYPE_CHECKING:  #522 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #522 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Done):  #522 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_8, Done, 'Done', 0)  # type: _coconut_matched_fields  #522 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #522 (line in Coconut source)
                _coconut_case_match_check_8 = True  #522 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #522 (line in Coconut source)
            return Done()  #522 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #523 (line in Coconut source)
        if TYPE_CHECKING:  #523 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #523 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #523 (line in Coconut source)
            error = _coconut_sentinel  #523 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Fail):  #523 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_8, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #523 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #523 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_41[0]  #523 (line in Coconut source)
                _coconut_case_match_check_8 = True  #523 (line in Coconut source)
        if _coconut_case_match_check_8:  #523 (line in Coconut source)
            error = _coconut_match_set_name_error  #523 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #523 (line in Coconut source)
            return Fail(error)  #523 (line in Coconut source)


    if _coconut_case_match_check_8 is False:  #520 (line in Coconut source)
        if TYPE_CHECKING:  #520 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #520 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Next, 2)[0] or Next) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Done, 0)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Fail, 1)[0] or Fail):  #520 (line in Coconut source)
                _coconut.match_already_handled()  #520 (line in Coconut source)
            else:  #520 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_8)  #520 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_8)  #520 (line in Coconut source)

    raise _coconut_MatchError('match entries:', _coconut_case_match_to_8)  #520 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEntriesNoFail)  #516 (line in Coconut source)


__all__ = [  #526 (line in Coconut source)
    "FileSize",  #527 (line in Coconut source)
    "Permissions",  #528 (line in Coconut source)
    "EpochTime",  #529 (line in Coconut source)
    "DevMajor",  #530 (line in Coconut source)
    "DevMinor",  #531 (line in Coconut source)
    "TypeCode",  #532 (line in Coconut source)
    "Ownership",  #533 (line in Coconut source)
    "Format",  #534 (line in Coconut source)
    "GenEntryContent",  #535 (line in Coconut source)
    "GenEntry",  #536 (line in Coconut source)
    "fromFilePathToNative",  #537 (line in Coconut source)
    "fromFilePathToWindowsPath",  #538 (line in Coconut source)
    "TarPath",  #539 (line in Coconut source)
    "fromTarPathToPosixPath",  #540 (line in Coconut source)
    "fromTarPath",  #541 (line in Coconut source)
    "fromTarPathToWindowsPath",  #542 (line in Coconut source)
    "ToTarPathResult",  #543 (line in Coconut source)
    "toTarPath_",  #544 (line in Coconut source)
    "toTarPath",  #545 (line in Coconut source)
    "LinkTarget",  #546 (line in Coconut source)
    "toLinkTarget",  #547 (line in Coconut source)
    "fromLinkTargetToPosixPath",  #548 (line in Coconut source)
    "fromLinkTarget",  #549 (line in Coconut source)
    "fromLinkTargetToWindowsPath",  #550 (line in Coconut source)
    "entryPath",  #551 (line in Coconut source)
    "ordinaryFilePermissions",  #552 (line in Coconut source)
    "symbolicLinkPermission",  #553 (line in Coconut source)
    "executableFilePermissions",  #554 (line in Coconut source)
    "directoryPermissions",  #555 (line in Coconut source)
    "simpleEntry",  #556 (line in Coconut source)
    "fileEntry",  #557 (line in Coconut source)
    "symlinkEntry",  #558 (line in Coconut source)
    "directoryEntry",  #559 (line in Coconut source)
    "longLinkEntry",  #560 (line in Coconut source)
    "longSymLinkEntry",  #561 (line in Coconut source)
    "Next",  #562 (line in Coconut source)
    "Done",  #563 (line in Coconut source)
    "Fail",  #564 (line in Coconut source)
    "unfoldEntries",  #565 (line in Coconut source)
    "foldEntries",  #566 (line in Coconut source)
    "foldlEntries",  #567 (line in Coconut source)
    "mapEntries",  #568 (line in Coconut source)
    "mapEntriesNoFail",  #569 (line in Coconut source)
    "EntryContent",  #570 (line in Coconut source)
    "Entry",  #571 (line in Coconut source)
    "GenEntries",  #572 (line in Coconut source)
    "Entries",  #573 (line in Coconut source)
    "V7Format",  #574 (line in Coconut source)
    "UstarFormat",  #575 (line in Coconut source)
    "GnuFormat",  #576 (line in Coconut source)
    "NormalFile",  #577 (line in Coconut source)
    "Directory",  #578 (line in Coconut source)
    "SymbolicLink",  #579 (line in Coconut source)
    "HardLink",  #580 (line in Coconut source)
    "CharacterDevice",  #581 (line in Coconut source)
    "BlockDevice",  #582 (line in Coconut source)
    "NamedPipe",  #583 (line in Coconut source)
    "OtherEntryType",  #584 (line in Coconut source)
    "FileNameEmpty",  #585 (line in Coconut source)
    "FileNameOK",  #586 (line in Coconut source)
    "FileNameTooLong"]  #587 (line in Coconut source)
