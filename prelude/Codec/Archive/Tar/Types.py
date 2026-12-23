#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2257e5cf

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../prelude-source/Codec/Archive/Tar/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Archive.Tar.Types: what's in a tar archive, which
prelude.Codec.Archive.Tar and its Entry module re-export.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



import os as _os  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import either  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.util import deriving  #10 (line in Coconut source)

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

class _coconut_union_Format(_coconut.union_base):  #40 (line in Coconut source)
    """
    data Format = V7Format | UstarFormat | GnuFormat
    -- UstarFormat is the one that everything can read
    """  #44 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[V7Format], _coconut.typing.Type[UstarFormat], _coconut.typing.Type[GnuFormat]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Format]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('V7Format', 'UstarFormat', 'GnuFormat')  #40 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Format'))(_coconut_union_Format)  #40 (line in Coconut source)
class V7Format(_coconut_union_Format, _coconut.collections.namedtuple("V7Format", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class UstarFormat(_coconut_union_Format, _coconut.collections.namedtuple("UstarFormat", ()), _coconut.union_variant):  #46 (line in Coconut source)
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

class GnuFormat(_coconut_union_Format, _coconut.collections.namedtuple("GnuFormat", ()), _coconut.union_variant):  #47 (line in Coconut source)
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



if TYPE_CHECKING:  #40 (line in Coconut source)
    Format = V7Format | UstarFormat | GnuFormat  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _coconut_union_Format.__union_variants__ = (V7Format, UstarFormat, GnuFormat)  #40 (line in Coconut source)
    _coconut_union_Format.__union__ = _coconut_union_Format  #40 (line in Coconut source)
    Format = _coconut_union_Format  #40 (line in Coconut source)

deriving("Ord", "Enum", "Bounded")(Format)  #50 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #76 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_GenEntryContent: 'GenEntryContent[_coconut.typing.Any, _coconut.typing.Any]'  #53 (line in Coconut source)
class _coconut_union_GenEntryContent(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #53 (line in Coconut source)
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
    """  #65 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    if TYPE_CHECKING:  #53 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_GenEntryContent[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #53 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GenEntryContent[_coconut.typing.Any, _coconut.typing.Any]]]'  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        _coconut_union_variants = ('NormalFile', 'Directory', 'SymbolicLink', 'HardLink', 'CharacterDevice', 'BlockDevice', 'NamedPipe', 'OtherEntryType')  #53 (line in Coconut source)

    if TYPE_CHECKING:  #76 (line in Coconut source)
        @_coconut_tco  #76 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[NormalFile[_coconut_typevar_C_0, _coconut_typevar_L_0], Directory[_coconut_typevar_C_0, _coconut_typevar_L_0], SymbolicLink[_coconut_typevar_C_0, _coconut_typevar_L_0], HardLink[_coconut_typevar_C_0, _coconut_typevar_L_0], CharacterDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], BlockDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], NamedPipe[_coconut_typevar_C_0, _coconut_typevar_L_0], OtherEntryType[_coconut_typevar_C_0, _coconut_typevar_L_0]], func: _coconut.typing.Callable[[_coconut_typevar_L_0], _coconut_typevar_M_0]) -> GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_M_0]:  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #76 (line in Coconut source)
    else:  #76 (line in Coconut source)
        @_coconut_tco  #76 (line in Coconut source)
        @_coconut_match_params('0 self, func')  #77 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #76 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #76 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #76 (line in Coconut source)
            if not _coconut_match_check_0:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
                if TYPE_CHECKING:  #78 (line in Coconut source)
                    _coconut_match_set_name_target = _coconut_sentinel  #78 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #78 (line in Coconut source)
                    target = _coconut_sentinel  #78 (line in Coconut source)
                    func = _coconut_sentinel  #78 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #78 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, SymbolicLink):  #78 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, SymbolicLink, 'SymbolicLink', 1, data=False)  #78 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #78 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #78 (line in Coconut source)
                            _coconut_match_set_name_target = _coconut_match_temp_2[0]  #78 (line in Coconut source)
                            if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                _coconut_match_check_0 = True  #78 (line in Coconut source)
                if _coconut_match_check_0:  #78 (line in Coconut source)
                    target = _coconut_match_set_name_target  #78 (line in Coconut source)
                    func = _coconut_match_set_name_func  #78 (line in Coconut source)

                    return SymbolicLink(func(target))  #78 (line in Coconut source)

            if not _coconut_match_check_0:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
                if TYPE_CHECKING:  #79 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                    _coconut_match_set_name_target = _coconut_sentinel  #79 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #79 (line in Coconut source)
                    target = _coconut_sentinel  #79 (line in Coconut source)
                    func = _coconut_sentinel  #79 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #79 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #79 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, HardLink):  #79 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, HardLink, 'HardLink', 1, data=False)  #79 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #79 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #79 (line in Coconut source)
                            _coconut_match_set_name_target = _coconut_match_temp_5[0]  #79 (line in Coconut source)
                            if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                _coconut_match_check_0 = True  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)
                    target = _coconut_match_set_name_target  #79 (line in Coconut source)
                    func = _coconut_match_set_name_func  #79 (line in Coconut source)

                    return HardLink(func(target))  #79 (line in Coconut source)

            if not _coconut_match_check_0:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #80 (line in Coconut source)
                if TYPE_CHECKING:  #80 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #80 (line in Coconut source)
                    self = _coconut_sentinel  #80 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_0 = True  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    self = _coconut_match_set_name_self  #80 (line in Coconut source)

                    return _coconut_tail_call_of(T.cast)(T.Any, self)  #80 (line in Coconut source)



            if _coconut_match_check_0 is False:  #76 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[M]:', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)
_coconut.class_named(_coconut_py_str('GenEntryContent'))(_coconut_union_GenEntryContent)  #53 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    class _coconut_data_fields_NormalFile(_coconut.typing.Tuple['_coconut_typevar_C_0', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #66 (line in Coconut source)
        __match_args__ = ('content', 'size')  #66 (line in Coconut source)
        def __new__(cls, content: '_coconut_typevar_C_0', size: 'int') -> 'NormalFile[_coconut_typevar_C_0, _coconut.typing.Any]':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def content(self) -> '_coconut_typevar_C_0':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def size(self) -> 'int':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    class _coconut_data_fields_NormalFile(_coconut.typing.NamedTuple("NormalFile", [("content", '_coconut_typevar_C_0'), ("size", 'int')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #66 (line in Coconut source)
        __slots__ = ()  #66 (line in Coconut source)
class NormalFile(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_NormalFile[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('content', 'size')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        content: _coconut_typevar_C_0  #66 (line in Coconut source)
        size: int  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content, size,) = _coconut.data_field_getters(2)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content', 'size'))  #66 (line in Coconut source)
class Directory(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.collections.namedtuple("Directory", ()), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ()  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)

if TYPE_CHECKING:  #68 (line in Coconut source)
    class _coconut_data_fields_SymbolicLink(_coconut.typing.Tuple['_coconut_typevar_L_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #68 (line in Coconut source)
        __match_args__ = ('target',)  #68 (line in Coconut source)
        def __new__(cls, target: '_coconut_typevar_L_0') -> 'SymbolicLink[_coconut.typing.Any, _coconut_typevar_L_0]':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def target(self) -> '_coconut_typevar_L_0':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    class _coconut_data_fields_SymbolicLink(_coconut.typing.NamedTuple("SymbolicLink", [("target", '_coconut_typevar_L_0')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #68 (line in Coconut source)
        __slots__ = ()  #68 (line in Coconut source)
class SymbolicLink(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_SymbolicLink[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('target',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        target: _coconut_typevar_L_0  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (target,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('target',))  #68 (line in Coconut source)
if TYPE_CHECKING:  #69 (line in Coconut source)
    class _coconut_data_fields_HardLink(_coconut.typing.Tuple['_coconut_typevar_L_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #69 (line in Coconut source)
        __match_args__ = ('target',)  #69 (line in Coconut source)
        def __new__(cls, target: '_coconut_typevar_L_0') -> 'HardLink[_coconut.typing.Any, _coconut_typevar_L_0]':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def target(self) -> '_coconut_typevar_L_0':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    class _coconut_data_fields_HardLink(_coconut.typing.NamedTuple("HardLink", [("target", '_coconut_typevar_L_0')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #69 (line in Coconut source)
        __slots__ = ()  #69 (line in Coconut source)
class HardLink(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_HardLink[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('target',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        target: _coconut_typevar_L_0  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (target,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('target',))  #69 (line in Coconut source)
if TYPE_CHECKING:  #70 (line in Coconut source)
    class _coconut_data_fields_CharacterDevice(_coconut.typing.Tuple['int', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #70 (line in Coconut source)
        __match_args__ = ('major', 'minor')  #70 (line in Coconut source)
        def __new__(cls, major: 'int', minor: 'int') -> 'CharacterDevice[_coconut.typing.Any, _coconut.typing.Any]':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def major(self) -> 'int':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def minor(self) -> 'int':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    class _coconut_data_fields_CharacterDevice(_coconut.typing.NamedTuple("CharacterDevice", [("major", 'int'), ("minor", 'int')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #70 (line in Coconut source)
        __slots__ = ()  #70 (line in Coconut source)
class CharacterDevice(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_CharacterDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('major', 'minor')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        major: int  #70 (line in Coconut source)
        minor: int  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (major, minor,) = _coconut.data_field_getters(2)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('major', 'minor'))  #70 (line in Coconut source)
if TYPE_CHECKING:  #71 (line in Coconut source)
    class _coconut_data_fields_BlockDevice(_coconut.typing.Tuple['int', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #71 (line in Coconut source)
        __match_args__ = ('major', 'minor')  #71 (line in Coconut source)
        def __new__(cls, major: 'int', minor: 'int') -> 'BlockDevice[_coconut.typing.Any, _coconut.typing.Any]':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
        @_coconut.property  #71 (line in Coconut source)
        def major(self) -> 'int':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
        @_coconut.property  #71 (line in Coconut source)
        def minor(self) -> 'int':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    class _coconut_data_fields_BlockDevice(_coconut.typing.NamedTuple("BlockDevice", [("major", 'int'), ("minor", 'int')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #71 (line in Coconut source)
        __slots__ = ()  #71 (line in Coconut source)
class BlockDevice(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_BlockDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('major', 'minor')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        major: int  #71 (line in Coconut source)
        minor: int  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (major, minor,) = _coconut.data_field_getters(2)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('major', 'minor'))  #71 (line in Coconut source)
class NamedPipe(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.collections.namedtuple("NamedPipe", ()), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ()  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

if TYPE_CHECKING:  #73 (line in Coconut source)
    class _coconut_data_fields_OtherEntryType(_coconut.typing.Tuple['str', 'bytes', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #73 (line in Coconut source)
        __match_args__ = ('code', 'content', 'size')  #73 (line in Coconut source)
        def __new__(cls, code: 'str', content: 'bytes', size: 'int') -> 'OtherEntryType[_coconut.typing.Any, _coconut.typing.Any]':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def code(self) -> 'str':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def content(self) -> 'bytes':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def size(self) -> 'int':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    class _coconut_data_fields_OtherEntryType(_coconut.typing.NamedTuple("OtherEntryType", [("code", 'str'), ("content", 'bytes'), ("size", 'int')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #73 (line in Coconut source)
        __slots__ = ()  #73 (line in Coconut source)
class OtherEntryType(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_OtherEntryType[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('code', 'content', 'size')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        code: str  #73 (line in Coconut source)
        content: bytes  #73 (line in Coconut source)
        size: int  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code, content, size,) = _coconut.data_field_getters(3)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code', 'content', 'size'))  #73 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    GenEntryContent = _coconut.typing.Union[NormalFile[_coconut_typevar_C_0, _coconut_typevar_L_0], Directory[_coconut_typevar_C_0, _coconut_typevar_L_0], SymbolicLink[_coconut_typevar_C_0, _coconut_typevar_L_0], HardLink[_coconut_typevar_C_0, _coconut_typevar_L_0], CharacterDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], BlockDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], NamedPipe[_coconut_typevar_C_0, _coconut_typevar_L_0], OtherEntryType[_coconut_typevar_C_0, _coconut_typevar_L_0]]  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _coconut_union_GenEntryContent.__union_variants__ = (NormalFile, Directory, SymbolicLink, HardLink, CharacterDevice, BlockDevice, NamedPipe, OtherEntryType)  #53 (line in Coconut source)
    _coconut_union_GenEntryContent.__union__ = _coconut_union_GenEntryContent  #53 (line in Coconut source)
    GenEntryContent = _coconut_union_GenEntryContent  #53 (line in Coconut source)

_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_L_1 = _coconut.typing.TypeVar("_coconut_typevar_L_1", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #103 (line in Coconut source)
_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #103 (line in Coconut source)
if TYPE_CHECKING:  #83 (line in Coconut source)
    class _coconut_data_fields_GenEntry(_coconut.typing.Tuple['_coconut_typevar_P_0', 'GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]', 'int', 'Ownership', 'int', 'Format'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_L_1]):  #83 (line in Coconut source)
        __match_args__ = ('entryTarPath', 'entryContent', 'entryPermissions', 'entryOwnership', 'entryTime', 'entryFormat')  #83 (line in Coconut source)
        def __new__(cls,  #83 (line in Coconut source)
            entryTarPath: '_coconut_typevar_P_0',  #84 (line in Coconut source)
            entryContent: 'GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]',  #85 (line in Coconut source)
            entryPermissions: 'int',  #86 (line in Coconut source)
            entryOwnership: 'Ownership',  #87 (line in Coconut source)
            entryTime: 'int',  #88 (line in Coconut source)
            entryFormat: 'Format'):  #89 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def entryTarPath(self) -> '_coconut_typevar_P_0':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def entryContent(self) -> 'GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def entryPermissions(self) -> 'int':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def entryOwnership(self) -> 'Ownership':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def entryTime(self) -> 'int':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def entryFormat(self) -> 'Format':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    class _coconut_data_fields_GenEntry(_coconut.typing.NamedTuple("GenEntry", [("entryTarPath", '_coconut_typevar_P_0'), ("entryContent", 'GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]'), ("entryPermissions", 'int'), ("entryOwnership", 'Ownership'), ("entryTime", 'int'), ("entryFormat", 'Format')]), _coconut.typing.Generic[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_L_1]):  #83 (line in Coconut source)
        __slots__ = ()  #83 (line in Coconut source)
class GenEntry(_coconut_data_fields_GenEntry[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_L_1], _coconut.typing.Generic[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_L_1]):  #83 (line in Coconut source)
    """
    data GenEntry content tarPath linkTarget = Entry
        {entryTarPath :: tarPath, entryContent :: GenEntryContent content linkTarget,
         entryPermissions :: Permissions, entryOwnership :: Ownership,
         entryTime :: EpochTime, entryFormat :: Format}
    -- something in an archive, and a Functor and Bifunctor over its links and
    --  its path. An Entry is one as it's written, whose content is bytes
    """  #98 (line in Coconut source)

    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('entryTarPath', 'entryContent', 'entryPermissions', 'entryOwnership', 'entryTime', 'entryFormat')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        entryTarPath: _coconut_typevar_P_0  #83 (line in Coconut source)
        entryContent: GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]  #83 (line in Coconut source)
        entryPermissions: int  #83 (line in Coconut source)
        entryOwnership: Ownership  #83 (line in Coconut source)
        entryTime: int  #83 (line in Coconut source)
        entryFormat: Format  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entryTarPath, entryContent, entryPermissions, entryOwnership, entryTime, entryFormat,) = _coconut.data_field_getters(6)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    def __new__(cls,  #83 (line in Coconut source)
        entryTarPath: _coconut_typevar_P_0,  #84 (line in Coconut source)
        entryContent: GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1],  #85 (line in Coconut source)
        entryPermissions: int=0o644,  #86 (line in Coconut source)
        entryOwnership: Ownership=Ownership(),  #87 (line in Coconut source)
        entryTime: int=0,  #88 (line in Coconut source)
        entryFormat: Format=UstarFormat()):  #89 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (entryTarPath, entryContent, entryPermissions, entryOwnership, entryTime, entryFormat))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3]}  #83 (line in Coconut source)
        _field_defaults = {"entryPermissions": __new__.__defaults__[0], "entryOwnership": __new__.__defaults__[1], "entryTime": __new__.__defaults__[2], "entryFormat": __new__.__defaults__[3]}  #83 (line in Coconut source)

    @_coconut_tco  #100 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_L_1], _coconut_typevar_M_1]) -> GenEntry[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_M_1]:  #100 (line in Coconut source)
        return _coconut_tail_call_of(self.__bimap__)(ident, func)  #101 (line in Coconut source)


    @_coconut_tco  #103 (line in Coconut source)
    def __bimap__(self, f: _coconut.typing.Callable[[_coconut_typevar_P_0], _coconut_typevar_Q_0], g: _coconut.typing.Callable[[_coconut_typevar_L_1], _coconut_typevar_M_2]) -> GenEntry[_coconut_typevar_C_1, _coconut_typevar_Q_0, _coconut_typevar_M_2]:  #103 (line in Coconut source)
        return _coconut_tail_call_of(T.cast)(  #104 (line in Coconut source)
            T.Any,  #105 (line in Coconut source)
            self._replace(  #106 (line in Coconut source)
                entryTarPath=f(self.entryTarPath),  #107 (line in Coconut source)
                entryContent=self.entryContent.__fmap__(g)))  #108 (line in Coconut source)


# Paths:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entryTarPath', 'entryContent', 'entryPermissions', 'entryOwnership', 'entryTime', 'entryFormat'))  #104 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def _encoded(path: str) -> bytes:  #116 (line in Coconut source)
    return _coconut_tail_call_of(path.encode)("utf-8", "surrogateescape")  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #116 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _decoded(path: bytes) -> str:  #119 (line in Coconut source)
    return _coconut_tail_call_of(path.decode)("utf-8", "surrogateescape")  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #119 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _native(path: str) -> str:  #122 (line in Coconut source)
    """A path with /s, with this system's separators."""  #123 (line in Coconut source)
    return _coconut_tail_call_of(path.replace)("/", _os.sep)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_native)  #122 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def _posix(path: str) -> str:  #127 (line in Coconut source)
    """A path with this system's separators, with /s."""  #128 (line in Coconut source)
    return _coconut_tail_call_of(path.replace)(_os.sep, "/")  #129 (line in Coconut source)


#: fromFilePathToNative :: FilePath -> FilePath
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_posix)  #127 (line in Coconut source)


fromFilePathToNative = _native  #133 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def fromFilePathToWindowsPath(path: str) -> str:  #136 (line in Coconut source)
    """
    fromFilePathToWindowsPath :: FilePath -> FilePath
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(path.replace)("/", "\\")  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFilePathToWindowsPath)  #136 (line in Coconut source)


class TarPath(_coconut.typing.NamedTuple("TarPath", [("name", 'bytes'), ("prefix", 'bytes')])):  #143 (line in Coconut source)
    """
    data TarPath
    -- a path as it's written in an archive, in at most 100 bytes, or 155 more
    --  if they can be divided at a /. Made with toTarPath
    """  #148 (line in Coconut source)

    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ('name', 'prefix')  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        name: bytes  #143 (line in Coconut source)
        prefix: bytes  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, prefix,) = _coconut.data_field_getters(2)  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)
    def __new__(cls, name: bytes, prefix: bytes=b""):  #143 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, prefix))  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #143 (line in Coconut source)
        _field_defaults = {"prefix": __new__.__defaults__[0]}  #143 (line in Coconut source)

    def __repr__(self) -> str:  #150 (line in Coconut source)
        return repr(fromTarPathToPosixPath(self))  #150 (line in Coconut source)


    def __showsPrec__(self, _: int) -> _coconut.typing.Callable[[str], str]:  #152 (line in Coconut source)
        return (_coconut_left_section(_coconut.operator.add, repr(self)))  #152 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'prefix'))  #152 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def fromTarPathToPosixPath(path: TarPath) -> str:  #155 (line in Coconut source)
    """
    fromTarPathToPosixPath :: TarPath -> FilePath
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(_decoded)(b"/".join((part for part in (path.prefix, path.name) if part)))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromTarPathToPosixPath)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def fromTarPath(path: TarPath) -> str:  #162 (line in Coconut source)
    """
    fromTarPath :: TarPath -> FilePath
    -- with the separators of the system that this runs on
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(_native)(fromTarPathToPosixPath(path))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromTarPath)  #162 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def fromTarPathToWindowsPath(path: TarPath) -> str:  #170 (line in Coconut source)
    """
    fromTarPathToWindowsPath :: TarPath -> FilePath
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(fromFilePathToWindowsPath)(fromTarPathToPosixPath(path))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromTarPathToWindowsPath)  #170 (line in Coconut source)


class _coconut_union_ToTarPathResult(_coconut.union_base):  #177 (line in Coconut source)
    """
    data ToTarPathResult = FileNameEmpty | FileNameOK TarPath | FileNameTooLong TarPath
    -- FileNameTooLong has as much of the name as there's room for
    """  #181 (line in Coconut source)
    __slots__ = ()  #177 (line in Coconut source)
    if TYPE_CHECKING:  #177 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FileNameEmpty], _coconut.typing.Type[FileNameOK], _coconut.typing.Type[FileNameTooLong]], ...]]'  #177 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ToTarPathResult]]'  #177 (line in Coconut source)
    else:  #177 (line in Coconut source)
        _coconut_union_variants = ('FileNameEmpty', 'FileNameOK', 'FileNameTooLong')  #177 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ToTarPathResult'))(_coconut_union_ToTarPathResult)  #177 (line in Coconut source)
class FileNameEmpty(_coconut_union_ToTarPathResult, _coconut.collections.namedtuple("FileNameEmpty", ()), _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ()  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)

class FileNameOK(_coconut_union_ToTarPathResult, _coconut.typing.NamedTuple("FileNameOK", [("path", 'TarPath')]), _coconut.union_variant):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('path',)  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        path: TarPath  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #183 (line in Coconut source)
class FileNameTooLong(_coconut_union_ToTarPathResult, _coconut.typing.NamedTuple("FileNameTooLong", [("path", 'TarPath')]), _coconut.union_variant):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('path',)  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        path: TarPath  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #184 (line in Coconut source)


if TYPE_CHECKING:  #177 (line in Coconut source)
    ToTarPathResult = FileNameEmpty | FileNameOK | FileNameTooLong  #177 (line in Coconut source)
else:  #177 (line in Coconut source)
    _coconut_union_ToTarPathResult.__union_variants__ = (FileNameEmpty, FileNameOK, FileNameTooLong)  #177 (line in Coconut source)
    _coconut_union_ToTarPathResult.__union__ = _coconut_union_ToTarPathResult  #177 (line in Coconut source)
    ToTarPathResult = _coconut_union_ToTarPathResult  #177 (line in Coconut source)

def _divided(path: bytes) -> _coconut.typing.Optional[TarPath]:  #187 (line in Coconut source)
    """path in two, at the first / that leaves a short enough name."""  #188 (line in Coconut source)
    ends = (i for i, c in enumerate(path) if c == 0x2F and 0 < i < len(path) - 1)  #189 (line in Coconut source)
    end = next((i for i in ends if len(path) - i - 1 <= 100), None)  #190 (line in Coconut source)
    return TarPath(path[end + 1:], path[:end]) if end is not None and end <= 155 else None  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divided)  #187 (line in Coconut source)


def toTarPath_(path: str) -> ToTarPathResult:  #194 (line in Coconut source)
    """
    toTarPath' :: FilePath -> ToTarPathResult
    -- a directory's path should end in a separator
    """  #198 (line in Coconut source)
    whole = _encoded(_posix(path))  #199 (line in Coconut source)
    if not whole:  #200 (line in Coconut source)
        return FileNameEmpty()  #201 (line in Coconut source)
    if len(whole) <= 100:  #202 (line in Coconut source)
        return FileNameOK(TarPath(whole))  #203 (line in Coconut source)
    divided = _divided(whole)  #204 (line in Coconut source)
    return FileNameTooLong(TarPath(whole[:100])) if divided is None else FileNameOK(divided)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTarPath_)  #194 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def toTarPath(isDir: bool, path: str) -> Either[str, TarPath]:  #208 (line in Coconut source)
    """
    toTarPath :: Bool -> FilePath -> Either String TarPath
    -- True if it's a directory's, whose name has to end in a separator
    """  #212 (line in Coconut source)
    whole = path + _os.sep if isDir and not path.endswith(("/", _os.sep)) else path  #213 (line in Coconut source)
    _coconut_case_match_to_0 = toTarPath_(whole)  #214 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #215 (line in Coconut source)
    if TYPE_CHECKING:  #215 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #215 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, FileNameEmpty):  #215 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is FileNameEmpty and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, FileNameEmpty, 'FileNameEmpty', 0)  #215 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #215 (line in Coconut source)
            _coconut_case_match_check_0 = True  #215 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #215 (line in Coconut source)
        return _coconut_tail_call_of(Left)("File name empty")  #215 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #216 (line in Coconut source)
        if TYPE_CHECKING:  #216 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #216 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_sentinel  #216 (line in Coconut source)
            found = _coconut_sentinel  #216 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FileNameOK):  #216 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is FileNameOK and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, FileNameOK, 'FileNameOK', 1)  #216 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #216 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_7[0]  #216 (line in Coconut source)
                _coconut_case_match_check_0 = True  #216 (line in Coconut source)
        if _coconut_case_match_check_0:  #216 (line in Coconut source)
            found = _coconut_match_set_name_found  #216 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #216 (line in Coconut source)
            return _coconut_tail_call_of(Right)(found)  #216 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #217 (line in Coconut source)
        if TYPE_CHECKING:  #217 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #217 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FileNameTooLong):  #217 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is FileNameTooLong and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, FileNameTooLong, 'FileNameTooLong', 1)  #217 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #217 (line in Coconut source)
                _coconut_case_match_check_0 = True  #217 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #217 (line in Coconut source)
            return _coconut_tail_call_of(Left)("File name too long: " + whole)  #217 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #214 (line in Coconut source)
        if TYPE_CHECKING:  #214 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #214 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, FileNameEmpty) or _coconut.isinstance(_coconut_case_match_to_0, FileNameOK) or _coconut.isinstance(_coconut_case_match_to_0, FileNameTooLong):  #214 (line in Coconut source)
                _coconut.match_already_handled()  #214 (line in Coconut source)
            else:  #214 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #214 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #214 (line in Coconut source)

    raise _coconut_MatchError('return match toTarPath_(whole):', _coconut_case_match_to_0)  #214 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTarPath)  #208 (line in Coconut source)


class LinkTarget(_coconut.typing.NamedTuple("LinkTarget", [("target", 'bytes')])):  #220 (line in Coconut source)
    """
    data LinkTarget
    -- what a link is to, in at most 100 bytes. Made with toLinkTarget
    """  #224 (line in Coconut source)


    __slots__ = ()  #220 (line in Coconut source)
    _coconut_is_data = True  #220 (line in Coconut source)
    __match_args__ = ('target',)  #220 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #220 (line in Coconut source)
    def __eq__(self, other):  #220 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #220 (line in Coconut source)
    def __hash__(self):  #220 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #220 (line in Coconut source)
    if not TYPE_CHECKING:  #220 (line in Coconut source)
        target: bytes  #220 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #220 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #220 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #220 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #220 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #220 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (target,) = _coconut.data_field_getters(1)  #220 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #220 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('target',))  #220 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def toLinkTarget(path: str) -> Maybe[LinkTarget]:  #227 (line in Coconut source)
    """
    toLinkTarget :: FilePath -> Maybe LinkTarget
    -- Nothing if it's absolute or too long
    """  #231 (line in Coconut source)
    if _os.path.isabs(path) or len(_encoded(path)) > 100:  #234 (line in Coconut source)
        return nothing  #233 (line in Coconut source)
    return _coconut_tail_call_of(Just)(LinkTarget(_encoded(_posix(path))))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLinkTarget)  #227 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def fromLinkTargetToPosixPath(link: LinkTarget) -> str:  #239 (line in Coconut source)
    """
    fromLinkTargetToPosixPath :: LinkTarget -> FilePath
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(_decoded)(link.target)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLinkTargetToPosixPath)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def fromLinkTarget(link: LinkTarget) -> str:  #246 (line in Coconut source)
    """
    fromLinkTarget :: LinkTarget -> FilePath
    -- with the separators of the system that this runs on
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(_native)(fromLinkTargetToPosixPath(link))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLinkTarget)  #246 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def fromLinkTargetToWindowsPath(link: LinkTarget) -> str:  #254 (line in Coconut source)
    """
    fromLinkTargetToWindowsPath :: LinkTarget -> FilePath
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(fromFilePathToWindowsPath)(fromLinkTargetToPosixPath(link))  #258 (line in Coconut source)


#: type EntryContent = GenEntryContent ByteString LinkTarget
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLinkTargetToWindowsPath)  #254 (line in Coconut source)


if TYPE_CHECKING:  #262 (line in Coconut source)
    EntryContent = _coconut.TypeAliasType("EntryContent", 'GenEntryContent[bytes, LinkTarget]')  # type: _coconut.typing.TypeAlias  #262 (line in Coconut source)
else:  #262 (line in Coconut source)
    EntryContent = _coconut_type_alias('EntryContent', 'GenEntryContent[bytes, LinkTarget]', _coconut.globals())  #262 (line in Coconut source)


#: type Entry = GenEntry ByteString TarPath LinkTarget
if TYPE_CHECKING:  #265 (line in Coconut source)
    Entry = _coconut.TypeAliasType("Entry", 'GenEntry[bytes, TarPath, LinkTarget]')  # type: _coconut.typing.TypeAlias  #265 (line in Coconut source)
else:  #265 (line in Coconut source)
    Entry = _coconut_type_alias('Entry', 'GenEntry[bytes, TarPath, LinkTarget]', _coconut.globals())  #265 (line in Coconut source)



@_coconut_tco  #268 (line in Coconut source)
def entryPath(entry: GenEntry[T.Any, TarPath, T.Any]) -> str:  #268 (line in Coconut source)
    """
    entryPath :: GenEntry content TarPath linkTarget -> FilePath
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(fromTarPath)(entry.entryTarPath)  #272 (line in Coconut source)


# Making entries:

#: ordinaryFilePermissions, symbolicLinkPermission, executableFilePermissions, directoryPermissions :: Permissions
if not TYPE_CHECKING: _coconut_lazy_annotate_def(entryPath)  #268 (line in Coconut source)


ordinaryFilePermissions = 0o644  #278 (line in Coconut source)
symbolicLinkPermission = 0o777  #279 (line in Coconut source)
executableFilePermissions = 0o755  #280 (line in Coconut source)
directoryPermissions = 0o755  #281 (line in Coconut source)


if TYPE_CHECKING:  #284 (line in Coconut source)
    def _permissions(content: GenEntryContent[T.Any, T.Any]) -> int:  #284 (line in Coconut source)
        """What the permissions of new content are."""  #284 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #284 (line in Coconut source)
else:  #284 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'GenEntryContent[T.Any, T.Any]', "return": 'int'})  #284 (line in Coconut source)
    def _permissions(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #284 (line in Coconut source)
        """What the permissions of new content are."""  #284 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #284 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #284 (line in Coconut source)

        if TYPE_CHECKING:  #284 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #284 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #284 (line in Coconut source)
        if not _coconut_match_check_1:  #287 (line in Coconut source)
            if _coconut_match_args_len == 1:  #287 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #287 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Directory):  #287 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Directory and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, Directory, 'Directory', 0)  #287 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #287 (line in Coconut source)
                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                            _coconut_match_check_1 = True  #287 (line in Coconut source)
            if _coconut_match_check_1:  #287 (line in Coconut source)

                return directoryPermissions  #287 (line in Coconut source)

        if not _coconut_match_check_1:  #288 (line in Coconut source)
            if TYPE_CHECKING:  #288 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #288 (line in Coconut source)
            if _coconut_match_args_len == 1:  #288 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #288 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, SymbolicLink):  #288 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is SymbolicLink and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, SymbolicLink, 'SymbolicLink', 1)  #288 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #288 (line in Coconut source)
                        if not _coconut_match_kwargs:  #288 (line in Coconut source)
                            _coconut_match_check_1 = True  #288 (line in Coconut source)
            if _coconut_match_check_1:  #288 (line in Coconut source)

                return symbolicLinkPermission  #288 (line in Coconut source)

        if not _coconut_match_check_1:  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #289 (line in Coconut source)
            if _coconut_match_args_len == 1:  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_1 = True  #289 (line in Coconut source)
            if _coconut_match_check_1:  #289 (line in Coconut source)

                return ordinaryFilePermissions  #289 (line in Coconut source)



        if _coconut_match_check_1 is False:  #284 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _permissions:', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)




_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #292 (line in Coconut source)
_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #292 (line in Coconut source)
_coconut_typevar_L_2 = _coconut.typing.TypeVar("_coconut_typevar_L_2", infer_variance=True)  #292 (line in Coconut source)

def simpleEntry(path: _coconut_typevar_P_1, content: GenEntryContent[_coconut_typevar_C_2, _coconut_typevar_L_2]) -> GenEntry[_coconut_typevar_C_2, _coconut_typevar_P_1, _coconut_typevar_L_2]:  #292 (line in Coconut source)
    """
    simpleEntry :: tarPath -> GenEntryContent content linkTarget -> GenEntry content tarPath linkTarget
    -- with the usual permissions, no owner, and no time
    """  #296 (line in Coconut source)
    return GenEntry(path, content, _permissions(content))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleEntry)  #292 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #300 (line in Coconut source)
def fileEntry(path: _coconut_typevar_P_2, content: bytes) -> GenEntry[bytes, _coconut_typevar_P_2, T.Any]:  #300 (line in Coconut source)
    """
    fileEntry :: tarPath -> ByteString -> GenEntry ByteString tarPath linkTarget
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(simpleEntry)(path, NormalFile(content, len(content)))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileEntry)  #300 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #307 (line in Coconut source)
_coconut_typevar_L_3 = _coconut.typing.TypeVar("_coconut_typevar_L_3", infer_variance=True)  #307 (line in Coconut source)

@_coconut_tco  #307 (line in Coconut source)
def symlinkEntry(path: _coconut_typevar_P_3, target: _coconut_typevar_L_3) -> GenEntry[T.Any, _coconut_typevar_P_3, _coconut_typevar_L_3]:  #307 (line in Coconut source)
    """
    symlinkEntry :: tarPath -> linkTarget -> GenEntry content tarPath linkTarget
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(simpleEntry)(path, SymbolicLink(target))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symlinkEntry)  #307 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #314 (line in Coconut source)

@_coconut_tco  #314 (line in Coconut source)
def directoryEntry(path: _coconut_typevar_P_4) -> GenEntry[T.Any, _coconut_typevar_P_4, T.Any]:  #314 (line in Coconut source)
    """
    directoryEntry :: tarPath -> GenEntry content tarPath linkTarget
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(simpleEntry)(path, Directory())  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(directoryEntry)  #314 (line in Coconut source)


def _long_entry(code: str, path: str) -> GenEntry[T.Any, TarPath, T.Any]:  #321 (line in Coconut source)
    content = _encoded(_posix(path))  #322 (line in Coconut source)
    return GenEntry(  #323 (line in Coconut source)
        TarPath(b"././@LongLink"),  #324 (line in Coconut source)
        OtherEntryType(code, content, len(content)),  #325 (line in Coconut source)
        entryFormat=GnuFormat())  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_long_entry)  #321 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def longLinkEntry(path: str) -> GenEntry[T.Any, TarPath, T.Any]:  #330 (line in Coconut source)
    """
    longLinkEntry :: FilePath -> GenEntry content TarPath linkTarget
    -- an entry with the path of the next one, which GNU's tar reads
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(_long_entry)("L", path)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(longLinkEntry)  #330 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def longSymLinkEntry(target: str) -> GenEntry[T.Any, TarPath, T.Any]:  #338 (line in Coconut source)
    """
    longSymLinkEntry :: FilePath -> GenEntry content TarPath linkTarget
    -- an entry with what the next one is a link to, which GNU's tar reads
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(_long_entry)("K", target)  #343 (line in Coconut source)


# Sequences of entries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(longSymLinkEntry)  #338 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #349 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #349 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #352 (line in Coconut source)
class _Entries(_coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_E_0]):  #349 (line in Coconut source)
    """What GenEntries' types have in common."""  #350 (line in Coconut source)

    @_coconut_tco  #352 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut_typevar_F_0]) -> GenEntries[_coconut_typevar_X_0, _coconut_typevar_F_0]:  #352 (line in Coconut source)
        return _coconut_tail_call_of(_with_end)(lambda: Done(), _coconut_forward_compose(func, Fail), self)  #353 (line in Coconut source)


    @_coconut_tco  #355 (line in Coconut source)
    def __mappend__(self, other: GenEntries[_coconut_typevar_X_0, _coconut_typevar_E_0]) -> GenEntries[_coconut_typevar_X_0, _coconut_typevar_E_0]:  #355 (line in Coconut source)
        return _coconut_tail_call_of(_with_end)(lambda: other, Fail, self)  #356 (line in Coconut source)


    @staticmethod  #358 (line in Coconut source)
    def __mempty__() -> T.Any:  #359 (line in Coconut source)
        return Done()  #359 (line in Coconut source)


    def __iter__(self) -> T.Iterator[_coconut_typevar_X_0]:  #361 (line in Coconut source)
        return iter(unfold(_each_entry, const(self)))  #361 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #363 (line in Coconut source)
        return (isinstance)(other, _Entries) and _as_list(self) == _as_list(other)  #364 (line in Coconut source)


    def __hash__(self) -> int:  #366 (line in Coconut source)
        return hash(tuple(_as_list(self)))  #366 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #366 (line in Coconut source)

_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #369 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #369 (line in Coconut source)
class Next(_Entries[_coconut_typevar_X_1, _coconut_typevar_E_1], _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_E_1]):  #369 (line in Coconut source)
    """Next :: GenEntry content tarPath linkTarget -> (() -> GenEntries content tarPath linkTarget e) -> GenEntries content tarPath linkTarget e"""  #370 (line in Coconut source)

    __match_args__ = ("entry", "rest")  #372 (line in Coconut source)

    def __init__(self, entry: _coconut_typevar_X_1, rest: _coconut.typing.Callable[[], GenEntries[_coconut_typevar_X_1, _coconut_typevar_E_1]]) -> None:  #374 (line in Coconut source)
        self.entry: _coconut_typevar_X_1 = entry  #375 (line in Coconut source)
        self.rest: _coconut.typing.Callable[[], GenEntries[_coconut_typevar_X_1, _coconut_typevar_E_1]] = rest  #376 (line in Coconut source)


    def __repr__(self) -> str:  #378 (line in Coconut source)
        return f"Next({self.entry!r}, ...)"  #378 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #378 (line in Coconut source)

_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #381 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #381 (line in Coconut source)
class Done(_Entries[_coconut_typevar_X_2, _coconut_typevar_E_2], _coconut.typing.Generic[_coconut_typevar_X_2, _coconut_typevar_E_2]):  #381 (line in Coconut source)
    """Done :: GenEntries content tarPath linkTarget e"""  #382 (line in Coconut source)

    __match_args__ = ()  #384 (line in Coconut source)

    def __repr__(self) -> str:  #386 (line in Coconut source)
        return "Done()"  #386 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #386 (line in Coconut source)

_coconut_typevar_X_3 = _coconut.typing.TypeVar("_coconut_typevar_X_3", infer_variance=True)  #389 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #389 (line in Coconut source)
class Fail(_Entries[_coconut_typevar_X_3, _coconut_typevar_E_3], _coconut.typing.Generic[_coconut_typevar_X_3, _coconut_typevar_E_3]):  #389 (line in Coconut source)
    """Fail :: e -> GenEntries content tarPath linkTarget e"""  #390 (line in Coconut source)

    __match_args__ = ("error",)  #392 (line in Coconut source)

    def __init__(self, error: _coconut_typevar_E_3) -> None:  #394 (line in Coconut source)
        self.error: _coconut_typevar_E_3 = error  #395 (line in Coconut source)


    def __repr__(self) -> str:  #397 (line in Coconut source)
        return f"Fail({self.error!r})"  #397 (line in Coconut source)


#: data GenEntries content tarPath linkTarget e
#:   = Next (GenEntry content tarPath linkTarget) (GenEntries content tarPath linkTarget e)
#:   | Done
#:   | Fail e
#: -- a lazy list of entries, that can end with an error. Here X is the type of
#: --  its entries, and what comes after one is a function of nothing, so that
#: --  an archive can be read as it's used. A for loop or a comprehension goes
#: --  over the entries, and raises the error; it's a Functor over the error,
#: --  and a Monoid

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #397 (line in Coconut source)

_coconut_typevar_X_4 = _coconut.typing.TypeVar("_coconut_typevar_X_4", infer_variance=True)  #409 (line in Coconut source)
_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #409 (line in Coconut source)
if TYPE_CHECKING:  #409 (line in Coconut source)
    GenEntries = _coconut.TypeAliasType("GenEntries", '_coconut.typing.Union[Next[_coconut_typevar_X_4, _coconut_typevar_E_4], Done[_coconut_typevar_X_4, _coconut_typevar_E_4], Fail[_coconut_typevar_X_4, _coconut_typevar_E_4]]', type_params=(_coconut_typevar_X_4, _coconut_typevar_E_4,))  # type: _coconut.typing.TypeAlias  #409 (line in Coconut source)
else:  #409 (line in Coconut source)
    GenEntries = _coconut_type_alias('GenEntries', '_coconut.typing.Union[Next[_coconut_typevar_X_4, _coconut_typevar_E_4], Done[_coconut_typevar_X_4, _coconut_typevar_E_4], Fail[_coconut_typevar_X_4, _coconut_typevar_E_4]]', _coconut.globals(), None, None, (_coconut_typevar_X_4, _coconut_typevar_E_4,))  #409 (line in Coconut source)



if TYPE_CHECKING:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    def _exception_in(error: T.Any) -> BaseException:  #412 (line in Coconut source)
        """What to raise for an error, which may be in an Either."""  #412 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #412 (line in Coconut source)
else:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    @_coconut_match_params('1 error', {"error": 'T.Any', "return": 'BaseException'})  #413 (line in Coconut source)
    def _exception_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #412 (line in Coconut source)
        """What to raise for an error, which may be in an Either."""  #412 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #412 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #412 (line in Coconut source)
        while True:  #412 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #412 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #412 (line in Coconut source)

            if TYPE_CHECKING:  #412 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #412 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #412 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #412 (line in Coconut source)
            if not _coconut_match_check_2:  #415 (line in Coconut source)
                if TYPE_CHECKING:  #415 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #415 (line in Coconut source)
                    e = _coconut_sentinel  #415 (line in Coconut source)
                if _coconut_match_args_len == 1:  #415 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #415 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Left):  #415 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  # type: _coconut_matched_fields  #415 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #415 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_14[0]  #415 (line in Coconut source)
                            if not _coconut_match_kwargs:  #415 (line in Coconut source)
                                _coconut_match_check_2 = True  #415 (line in Coconut source)
                if _coconut_match_check_2:  #415 (line in Coconut source)
                    e = _coconut_match_set_name_e  #415 (line in Coconut source)

                    try:  #415 (line in Coconut source)
                        _coconut_tre_check_0 = _exception_in is _coconut_recursive_func_0  #415 (line in Coconut source)
                    except _coconut.NameError:  #415 (line in Coconut source)
                        _coconut_tre_check_0 = False  #415 (line in Coconut source)
                    if _coconut_tre_check_0:  #415 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(e)  #415 (line in Coconut source)
                        continue  #415 (line in Coconut source)
                    else:  #415 (line in Coconut source)
                        return _coconut_tail_call_of(_exception_in)(e)  #415 (line in Coconut source)


            if not _coconut_match_check_2:  #416 (line in Coconut source)
                if TYPE_CHECKING:  #416 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #416 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #416 (line in Coconut source)
                    e = _coconut_sentinel  #416 (line in Coconut source)
                if _coconut_match_args_len == 1:  #416 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #416 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Right):  #416 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Right, 'Right', 1)  # type: _coconut_matched_fields  #416 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #416 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_16[0]  #416 (line in Coconut source)
                            if not _coconut_match_kwargs:  #416 (line in Coconut source)
                                _coconut_match_check_2 = True  #416 (line in Coconut source)
                if _coconut_match_check_2:  #416 (line in Coconut source)
                    e = _coconut_match_set_name_e  #416 (line in Coconut source)

                    try:  #416 (line in Coconut source)
                        _coconut_tre_check_0 = _exception_in is _coconut_recursive_func_0  #416 (line in Coconut source)
                    except _coconut.NameError:  #416 (line in Coconut source)
                        _coconut_tre_check_0 = False  #416 (line in Coconut source)
                    if _coconut_tre_check_0:  #416 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(e)  #416 (line in Coconut source)
                        continue  #416 (line in Coconut source)
                    else:  #416 (line in Coconut source)
                        return _coconut_tail_call_of(_exception_in)(e)  #416 (line in Coconut source)


            if not _coconut_match_check_2:  #417 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #417 (line in Coconut source)
                if TYPE_CHECKING:  #417 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #417 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #417 (line in Coconut source)
                    e = _coconut_sentinel  #417 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #417 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #417 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, BaseException):  #417 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_17  #417 (line in Coconut source)
                        if not _coconut_match_kwargs:  #417 (line in Coconut source)
                            _coconut_match_check_2 = True  #417 (line in Coconut source)
                if _coconut_match_check_2:  #417 (line in Coconut source)
                    e = _coconut_match_set_name_e  #417 (line in Coconut source)

                    return e  #417 (line in Coconut source)

            if not _coconut_match_check_2:  #418 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #418 (line in Coconut source)
                if TYPE_CHECKING:  #418 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #418 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #418 (line in Coconut source)
                    e = _coconut_sentinel  #418 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #418 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #418 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_18  #418 (line in Coconut source)
                    if not _coconut_match_kwargs:  #418 (line in Coconut source)
                        _coconut_match_check_2 = True  #418 (line in Coconut source)
                if _coconut_match_check_2:  #418 (line in Coconut source)
                    e = _coconut_match_set_name_e  #418 (line in Coconut source)

                    return _coconut_tail_call_of(ValueError)(e)  #418 (line in Coconut source)



            if _coconut_match_check_2 is False:  #412 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _exception_in:', _coconut_match_args, _coconut_match_kwargs)  #412 (line in Coconut source)
            return None  #412 (line in Coconut source)

    _coconut_recursive_func_0 = _exception_in  #412 (line in Coconut source)



def _each_entry(state: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #421 (line in Coconut source)
    _coconut_case_match_to_1 = state()  #422 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #423 (line in Coconut source)
    if TYPE_CHECKING:  #423 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #423 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut_sentinel  #423 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #423 (line in Coconut source)
        entry = _coconut_sentinel  #423 (line in Coconut source)
        rest = _coconut_sentinel  #423 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Next):  #423 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_1, Next, 'Next', 2)  # type: _coconut_matched_fields  #423 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #423 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_19[0]  #423 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_19[1]  #423 (line in Coconut source)
            _coconut_case_match_check_1 = True  #423 (line in Coconut source)
    if _coconut_case_match_check_1:  #423 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #423 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #423 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #423 (line in Coconut source)
        return (entry, rest)  #424 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #425 (line in Coconut source)
        if TYPE_CHECKING:  #425 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #425 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #425 (line in Coconut source)
            error = _coconut_sentinel  #425 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Fail):  #425 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_1, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #425 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #425 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_20[0]  #425 (line in Coconut source)
                _coconut_case_match_check_1 = True  #425 (line in Coconut source)
        if _coconut_case_match_check_1:  #425 (line in Coconut source)
            error = _coconut_match_set_name_error  #425 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #425 (line in Coconut source)
            raise _exception_in(error)  #426 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #427 (line in Coconut source)
        return None  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_entry)  #421 (line in Coconut source)


def _each_item(state: T.Any) -> T.Any:  #431 (line in Coconut source)
    if state is None:  #432 (line in Coconut source)
        return None  #433 (line in Coconut source)
    _coconut_case_match_to_2 = state()  #434 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #435 (line in Coconut source)
    if TYPE_CHECKING:  #435 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #435 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut_sentinel  #435 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #435 (line in Coconut source)
        entry = _coconut_sentinel  #435 (line in Coconut source)
        rest = _coconut_sentinel  #435 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Next):  #435 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_2, Next, 'Next', 2)  # type: _coconut_matched_fields  #435 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #435 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_21[0]  #435 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_21[1]  #435 (line in Coconut source)
            _coconut_case_match_check_2 = True  #435 (line in Coconut source)
    if _coconut_case_match_check_2:  #435 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #435 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #435 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #435 (line in Coconut source)
        return (entry, rest)  #436 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #437 (line in Coconut source)
        if TYPE_CHECKING:  #437 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #437 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #437 (line in Coconut source)
            error = _coconut_sentinel  #437 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Fail):  #437 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_2, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #437 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #437 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_22[0]  #437 (line in Coconut source)
                _coconut_case_match_check_2 = True  #437 (line in Coconut source)
        if _coconut_case_match_check_2:  #437 (line in Coconut source)
            error = _coconut_match_set_name_error  #437 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #437 (line in Coconut source)
            return ((Fail, error), None)  #438 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #439 (line in Coconut source)
        return None  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_item)  #431 (line in Coconut source)


def _as_list(entries: T.Any) -> T.List[T.Any]:  #443 (line in Coconut source)
    """The entries, and then the error, if that's how they end."""  #444 (line in Coconut source)
    return list(unfold(_each_item, const(entries)))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_list)  #443 (line in Coconut source)


def _next(entry: T.Any, rest: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #448 (line in Coconut source)
    """Next, whose rest is only found once."""  #449 (line in Coconut source)
    return Next(entry, memoize(1)(rest))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #448 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def _with_end(done: _coconut.typing.Callable[[], T.Any], failed: _coconut.typing.Callable[[T.Any], T.Any], entries: T.Any) -> T.Any:  #453 (line in Coconut source)
    """The entries, but with something else at the end."""  #454 (line in Coconut source)
    _coconut_case_match_to_3 = entries  #455 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #456 (line in Coconut source)
    if TYPE_CHECKING:  #456 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #456 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut_sentinel  #456 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #456 (line in Coconut source)
        entry = _coconut_sentinel  #456 (line in Coconut source)
        rest = _coconut_sentinel  #456 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Next):  #456 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_3, Next, 'Next', 2)  # type: _coconut_matched_fields  #456 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #456 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_23[0]  #456 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_23[1]  #456 (line in Coconut source)
            _coconut_case_match_check_3 = True  #456 (line in Coconut source)
    if _coconut_case_match_check_3:  #456 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #456 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #456 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #456 (line in Coconut source)
        return _coconut_tail_call_of(_next)(entry, lambda: _with_end(done, failed, rest()))  #456 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #457 (line in Coconut source)
        if TYPE_CHECKING:  #457 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #457 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #457 (line in Coconut source)
            error = _coconut_sentinel  #457 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Fail):  #457 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_3, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #457 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #457 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_24[0]  #457 (line in Coconut source)
                _coconut_case_match_check_3 = True  #457 (line in Coconut source)
        if _coconut_case_match_check_3:  #457 (line in Coconut source)
            error = _coconut_match_set_name_error  #457 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #457 (line in Coconut source)
            return _coconut_tail_call_of(failed)(error)  #457 (line in Coconut source)
    return _coconut_tail_call_of(done)()  #458 (line in Coconut source)


#: type Entries e = GenEntries ByteString TarPath LinkTarget e
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_end)  #453 (line in Coconut source)


_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #462 (line in Coconut source)
if TYPE_CHECKING:  #462 (line in Coconut source)
    Entries = _coconut.TypeAliasType("Entries", 'GenEntries[Entry, _coconut_typevar_E_5]', type_params=(_coconut_typevar_E_5,))  # type: _coconut.typing.TypeAlias  #462 (line in Coconut source)
else:  #462 (line in Coconut source)
    Entries = _coconut_type_alias('Entries', 'GenEntries[Entry, _coconut_typevar_E_5]', _coconut.globals(), None, None, (_coconut_typevar_E_5,))  #462 (line in Coconut source)



_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #465 (line in Coconut source)
_coconut_typevar_X_5 = _coconut.typing.TypeVar("_coconut_typevar_X_5", infer_variance=True)  #465 (line in Coconut source)
_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #465 (line in Coconut source)

@_coconut_tco  #465 (line in Coconut source)
def unfoldEntries(func: _coconut.typing.Callable[[_coconut_typevar_S_0], Either[_coconut_typevar_E_6, Maybe[(_coconut.typing.Tuple[_coconut_typevar_X_5, _coconut_typevar_S_0])]]], x: _coconut_typevar_S_0) -> GenEntries[_coconut_typevar_X_5, _coconut_typevar_E_6]:  #465 (line in Coconut source)
    """
    unfoldEntries :: (a -> Either e (Maybe (GenEntry content tarPath linkTarget, a))) -> a -> GenEntries content tarPath linkTarget e
    -- func is called again as each entry is needed
    """  #469 (line in Coconut source)
    _coconut_case_match_to_4 = func(x)  #470 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #471 (line in Coconut source)
    if TYPE_CHECKING:  #471 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #471 (line in Coconut source)
        _coconut_match_set_name_error = _coconut_sentinel  #471 (line in Coconut source)
        error = _coconut_sentinel  #471 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Left):  #471 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #471 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #471 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_match_temp_25[0]  #471 (line in Coconut source)
            _coconut_case_match_check_4 = True  #471 (line in Coconut source)
    if _coconut_case_match_check_4:  #471 (line in Coconut source)
        error = _coconut_match_set_name_error  #471 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #471 (line in Coconut source)
        return Fail(error)  #471 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #472 (line in Coconut source)
        if TYPE_CHECKING:  #472 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #472 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_sentinel  #472 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #472 (line in Coconut source)
            entry = _coconut_sentinel  #472 (line in Coconut source)
            y = _coconut_sentinel  #472 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Right):  #472 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #472 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #472 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_temp_26[0]  #472 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Just):  #472 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Just, 'Just', 1)  # type: _coconut_matched_fields  #472 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #472 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28[0]  #472 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2):  #472 (line in Coconut source)
                            _coconut_match_set_name_entry = _coconut_match_temp_29[0]  #472 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_29[1]  #472 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #472 (line in Coconut source)
        if _coconut_case_match_check_4:  #472 (line in Coconut source)
            entry = _coconut_match_set_name_entry  #472 (line in Coconut source)
            y = _coconut_match_set_name_y  #472 (line in Coconut source)
        if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #472 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right(Just((entry, y))) = _next(entry, () => unfoldEntries(func, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #472 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #472 (line in Coconut source)
            return _coconut_tail_call_of(_next)(entry, lambda: unfoldEntries(func, y))  #472 (line in Coconut source)
    return Done()  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldEntries)  #465 (line in Coconut source)


_coconut_typevar_X_6 = _coconut.typing.TypeVar("_coconut_typevar_X_6", infer_variance=True)  #476 (line in Coconut source)
_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #476 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #476 (line in Coconut source)

@_coconut_tco  #476 (line in Coconut source)
def foldEntries(next_: _coconut.typing.Callable[[_coconut_typevar_X_6, _coconut_typevar_R_0], _coconut_typevar_R_0], done: _coconut_typevar_R_0, fail: _coconut.typing.Callable[[_coconut_typevar_E_7], _coconut_typevar_R_0], entries: GenEntries[_coconut_typevar_X_6, _coconut_typevar_E_7]) -> _coconut_typevar_R_0:  #476 (line in Coconut source)
    """
    foldEntries :: (GenEntry content tarPath linkTarget -> a -> a) -> a -> (e -> a) -> GenEntries content tarPath linkTarget e -> a
    -- from the last entry to the first
    """  #480 (line in Coconut source)
    _coconut_case_match_to_5 = foldlEntries(lambda seen, entry: (entry, seen), T.cast(T.Any, None), entries)  #481 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #482 (line in Coconut source)
    if TYPE_CHECKING:  #482 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #482 (line in Coconut source)
        _coconut_match_set_name_error = _coconut_sentinel  #482 (line in Coconut source)
        _coconut_match_set_name_seen = _coconut_sentinel  #482 (line in Coconut source)
        error = _coconut_sentinel  #482 (line in Coconut source)
        seen = _coconut_sentinel  #482 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Left):  #482 (line in Coconut source)
        _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #482 (line in Coconut source)
        if _coconut_match_temp_30 is not None:  #482 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_temp_30[0]  #482 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2):  #482 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_31[0]  #482 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_31[1]  #482 (line in Coconut source)
                _coconut_case_match_check_5 = True  #482 (line in Coconut source)
    if _coconut_case_match_check_5:  #482 (line in Coconut source)
        error = _coconut_match_set_name_error  #482 (line in Coconut source)
        seen = _coconut_match_set_name_seen  #482 (line in Coconut source)
    if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #482 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((error, seen)) = _unwound(next_, fail(error), seen)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #482 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #482 (line in Coconut source)
        return _coconut_tail_call_of(_unwound)(next_, fail(error), seen)  #482 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #483 (line in Coconut source)
        if TYPE_CHECKING:  #483 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #483 (line in Coconut source)
            _coconut_match_set_name_seen = _coconut_sentinel  #483 (line in Coconut source)
            seen = _coconut_sentinel  #483 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Right):  #483 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #483 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #483 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_32[0]  #483 (line in Coconut source)
                _coconut_case_match_check_5 = True  #483 (line in Coconut source)
        if _coconut_case_match_check_5:  #483 (line in Coconut source)
            seen = _coconut_match_set_name_seen  #483 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #483 (line in Coconut source)
            return _coconut_tail_call_of(_unwound)(next_, done, seen)  #483 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #481 (line in Coconut source)
        if TYPE_CHECKING:  #481 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #481 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #481 (line in Coconut source)
                _coconut.match_already_handled()  #481 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #481 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #481 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Left)(_coconut_case_match_to_5)[0]  #481 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #481 (line in Coconut source)
                    _coconut.match_already_handled()  #481 (line in Coconut source)
                else:  #481 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #481 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #481 (line in Coconut source)
            else:  #481 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #481 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #481 (line in Coconut source)

    raise _coconut_MatchError('match foldlEntries((seen, entry) => (entry, seen), T.cast(T.Any, None), entries):', _coconut_case_match_to_5)  #481 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldEntries)  #476 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def _unwound(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], result: T.Any, seen: T.Any) -> T.Any:  #486 (line in Coconut source)
    while True:  #486 (line in Coconut source)
        if seen is None:  #487 (line in Coconut source)
            return result  #488 (line in Coconut source)
        entry, before = seen  #489 (line in Coconut source)
        try:  #490 (line in Coconut source)
            _coconut_tre_check_0 = _unwound is _coconut_recursive_func_1  #490 (line in Coconut source)
        except _coconut.NameError:  #490 (line in Coconut source)
            _coconut_tre_check_0 = False  #490 (line in Coconut source)
        if _coconut_tre_check_0:  #490 (line in Coconut source)
            (func, result, seen,) = (func, func(entry, result), before,)  #490 (line in Coconut source)
            continue  #490 (line in Coconut source)
        else:  #490 (line in Coconut source)
            return _coconut_tail_call_of(_unwound)(func, func(entry, result), before)  #490 (line in Coconut source)
        return None  #486 (line in Coconut source)


_coconut_recursive_func_1 = _unwound  #486 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwound)  #486 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #493 (line in Coconut source)
_coconut_typevar_X_7 = _coconut.typing.TypeVar("_coconut_typevar_X_7", infer_variance=True)  #493 (line in Coconut source)
_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #493 (line in Coconut source)

@_coconut_tco  #493 (line in Coconut source)
def foldlEntries(func: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_X_7], _coconut_typevar_A_0], x: _coconut_typevar_A_0, entries: GenEntries[_coconut_typevar_X_7, _coconut_typevar_E_8]) -> Either[(_coconut.typing.Tuple[_coconut_typevar_E_8, _coconut_typevar_A_0]), _coconut_typevar_A_0]:  #493 (line in Coconut source)
    """
    foldlEntries :: (a -> GenEntry content tarPath linkTarget -> a) -> a -> GenEntries content tarPath linkTarget e -> Either (e, a) a
    -- from the first entry to the last, with the error if there is one
    """  #497 (line in Coconut source)
    while True:  #493 (line in Coconut source)
        _coconut_case_match_to_6 = entries  #497 (line in Coconut source)
        _coconut_case_match_check_6 = False  # type: _coconut.bool  #499 (line in Coconut source)
        if TYPE_CHECKING:  #499 (line in Coconut source)
            _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #499 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_sentinel  #499 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #499 (line in Coconut source)
            entry = _coconut_sentinel  #499 (line in Coconut source)
            rest = _coconut_sentinel  #499 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Next):  #499 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_6, Next, 'Next', 2)  # type: _coconut_matched_fields  #499 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #499 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_temp_33[0]  #499 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_33[1]  #499 (line in Coconut source)
                _coconut_case_match_check_6 = True  #499 (line in Coconut source)
        if _coconut_case_match_check_6:  #499 (line in Coconut source)
            entry = _coconut_match_set_name_entry  #499 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #499 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #499 (line in Coconut source)
            try:  #500 (line in Coconut source)
                _coconut_tre_check_0 = foldlEntries is _coconut_recursive_func_2  #500 (line in Coconut source)
            except _coconut.NameError:  #500 (line in Coconut source)
                _coconut_tre_check_0 = False  #500 (line in Coconut source)
            if _coconut_tre_check_0:  #500 (line in Coconut source)
                (func, x, entries,) = (func, func(x, entry), rest(),)  #500 (line in Coconut source)
                continue  #500 (line in Coconut source)
            else:  #500 (line in Coconut source)
                return _coconut_tail_call_of(foldlEntries)(func, func(x, entry), rest())  #500 (line in Coconut source)

        if _coconut_case_match_check_6 is False:  #501 (line in Coconut source)
            if TYPE_CHECKING:  #501 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #501 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Done):  #501 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_6, Done, 'Done', 0)  # type: _coconut_matched_fields  #501 (line in Coconut source)
                if _coconut_match_temp_34 is not None:  #501 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #501 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #501 (line in Coconut source)
                return _coconut_tail_call_of(Right)(x)  #502 (line in Coconut source)
        if _coconut_case_match_check_6 is False:  #503 (line in Coconut source)
            if TYPE_CHECKING:  #503 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #503 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_sentinel  #503 (line in Coconut source)
                error = _coconut_sentinel  #503 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Fail):  #503 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_6, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #503 (line in Coconut source)
                if _coconut_match_temp_35 is not None:  #503 (line in Coconut source)
                    _coconut_match_set_name_error = _coconut_match_temp_35[0]  #503 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #503 (line in Coconut source)
            if _coconut_case_match_check_6:  #503 (line in Coconut source)
                error = _coconut_match_set_name_error  #503 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #503 (line in Coconut source)
                return _coconut_tail_call_of(Left)((error, x))  #504 (line in Coconut source)


        if _coconut_case_match_check_6 is False:  #498 (line in Coconut source)
            if TYPE_CHECKING:  #498 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #498 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Next, 2)[0] or Next) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Done, 0)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Fail, 1)[0] or Fail):  #498 (line in Coconut source)
                    _coconut.match_already_handled()  #498 (line in Coconut source)
                else:  #498 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_6)  #498 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_6)  #498 (line in Coconut source)
                try: assert not _coconut.isinstance(entries, (_coconut.unhandled_data_type(Next, 2)[0] or Next, _coconut.unhandled_data_type(Done, 0)[0] or Done, _coconut.unhandled_data_type(Fail, 1)[0] or Fail))  #498 (line in Coconut source)
                finally: pass  #498 (line in Coconut source)
        return None  #493 (line in Coconut source)
_coconut_recursive_func_2 = foldlEntries  #493 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlEntries)  #493 (line in Coconut source)


_coconut_typevar_X_8 = _coconut.typing.TypeVar("_coconut_typevar_X_8", infer_variance=True)  #507 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #507 (line in Coconut source)
_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #507 (line in Coconut source)
_coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #507 (line in Coconut source)

@_coconut_tco  #507 (line in Coconut source)
def mapEntries(func: _coconut.typing.Callable[[_coconut_typevar_X_8], Either[_coconut_typevar_F_1, _coconut_typevar_Y_0]], entries: GenEntries[_coconut_typevar_X_8, _coconut_typevar_E_9]) -> GenEntries[_coconut_typevar_Y_0, Either[_coconut_typevar_E_9, _coconut_typevar_F_1]]:  #507 (line in Coconut source)
    """
    mapEntries :: (GenEntry content tarPath linkTarget -> Either e' (GenEntry content tarPath linkTarget)) -> GenEntries content tarPath linkTarget e -> GenEntries content tarPath linkTarget (Either e e')
    -- which stops at the first entry that func gives an error for
    """  #511 (line in Coconut source)
    _coconut_case_match_to_7 = entries  #512 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #513 (line in Coconut source)
    if TYPE_CHECKING:  #513 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #513 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Done):  #513 (line in Coconut source)
        _coconut_match_temp_36 = _coconut_match_fields(_coconut_case_match_to_7, Done, 'Done', 0)  # type: _coconut_matched_fields  #513 (line in Coconut source)
        if _coconut_match_temp_36 is not None:  #513 (line in Coconut source)
            _coconut_case_match_check_7 = True  #513 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #513 (line in Coconut source)
        return Done()  #513 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #514 (line in Coconut source)
        if TYPE_CHECKING:  #514 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #514 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #514 (line in Coconut source)
            error = _coconut_sentinel  #514 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Fail):  #514 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_fields(_coconut_case_match_to_7, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #514 (line in Coconut source)
            if _coconut_match_temp_37 is not None:  #514 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_37[0]  #514 (line in Coconut source)
                _coconut_case_match_check_7 = True  #514 (line in Coconut source)
        if _coconut_case_match_check_7:  #514 (line in Coconut source)
            error = _coconut_match_set_name_error  #514 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #514 (line in Coconut source)
            return Fail(Left(error))  #514 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #515 (line in Coconut source)
        if TYPE_CHECKING:  #515 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #515 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_sentinel  #515 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #515 (line in Coconut source)
            entry = _coconut_sentinel  #515 (line in Coconut source)
            rest = _coconut_sentinel  #515 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Next):  #515 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_match_fields(_coconut_case_match_to_7, Next, 'Next', 2)  # type: _coconut_matched_fields  #515 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #515 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_temp_38[0]  #515 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_38[1]  #515 (line in Coconut source)
                _coconut_case_match_check_7 = True  #515 (line in Coconut source)
        if _coconut_case_match_check_7:  #515 (line in Coconut source)
            entry = _coconut_match_set_name_entry  #515 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #515 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #515 (line in Coconut source)
            return _coconut_tail_call_of(either)(_coconut_forward_compose(Right, Fail), _coconut_complex_partial(_next, {1: lambda: mapEntries(func, rest())}, 2, ()), func(entry))  #515 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #512 (line in Coconut source)
        if TYPE_CHECKING:  #512 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #512 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Done, 0)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Fail, 1)[0] or Fail) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Next, 2)[0] or Next):  #512 (line in Coconut source)
                _coconut.match_already_handled()  #512 (line in Coconut source)
            else:  #512 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #512 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #512 (line in Coconut source)

    raise _coconut_MatchError('match entries:', _coconut_case_match_to_7)  #512 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEntries)  #507 (line in Coconut source)


_coconut_typevar_X_9 = _coconut.typing.TypeVar("_coconut_typevar_X_9", infer_variance=True)  #518 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #518 (line in Coconut source)
_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #518 (line in Coconut source)

@_coconut_tco  #518 (line in Coconut source)
def mapEntriesNoFail(func: _coconut.typing.Callable[[_coconut_typevar_X_9], _coconut_typevar_Y_1], entries: GenEntries[_coconut_typevar_X_9, _coconut_typevar_E_10]) -> GenEntries[_coconut_typevar_Y_1, _coconut_typevar_E_10]:  #518 (line in Coconut source)
    """
    mapEntriesNoFail :: (GenEntry content tarPath linkTarget -> GenEntry content tarPath linkTarget) -> GenEntries content tarPath linkTarget e -> GenEntries content tarPath linkTarget e
    """  #521 (line in Coconut source)
    _coconut_case_match_to_8 = entries  #522 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #523 (line in Coconut source)
    if TYPE_CHECKING:  #523 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #523 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut_sentinel  #523 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #523 (line in Coconut source)
        entry = _coconut_sentinel  #523 (line in Coconut source)
        rest = _coconut_sentinel  #523 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, Next):  #523 (line in Coconut source)
        _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_8, Next, 'Next', 2)  # type: _coconut_matched_fields  #523 (line in Coconut source)
        if _coconut_match_temp_39 is not None:  #523 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_39[0]  #523 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_39[1]  #523 (line in Coconut source)
            _coconut_case_match_check_8 = True  #523 (line in Coconut source)
    if _coconut_case_match_check_8:  #523 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #523 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #523 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #523 (line in Coconut source)
        return _coconut_tail_call_of(_next)(func(entry), lambda: mapEntriesNoFail(func, rest()))  #523 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #524 (line in Coconut source)
        if TYPE_CHECKING:  #524 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #524 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Done):  #524 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_8, Done, 'Done', 0)  # type: _coconut_matched_fields  #524 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #524 (line in Coconut source)
                _coconut_case_match_check_8 = True  #524 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #524 (line in Coconut source)
            return Done()  #524 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #525 (line in Coconut source)
        if TYPE_CHECKING:  #525 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #525 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #525 (line in Coconut source)
            error = _coconut_sentinel  #525 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Fail):  #525 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_8, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #525 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #525 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_41[0]  #525 (line in Coconut source)
                _coconut_case_match_check_8 = True  #525 (line in Coconut source)
        if _coconut_case_match_check_8:  #525 (line in Coconut source)
            error = _coconut_match_set_name_error  #525 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #525 (line in Coconut source)
            return Fail(error)  #525 (line in Coconut source)


    if _coconut_case_match_check_8 is False:  #522 (line in Coconut source)
        if TYPE_CHECKING:  #522 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #522 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Next, 2)[0] or Next) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Done, 0)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Fail, 1)[0] or Fail):  #522 (line in Coconut source)
                _coconut.match_already_handled()  #522 (line in Coconut source)
            else:  #522 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_8)  #522 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_8)  #522 (line in Coconut source)

    raise _coconut_MatchError('match entries:', _coconut_case_match_to_8)  #522 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEntriesNoFail)  #518 (line in Coconut source)


__all__ = [  #528 (line in Coconut source)
    "FileSize",  #529 (line in Coconut source)
    "Permissions",  #530 (line in Coconut source)
    "EpochTime",  #531 (line in Coconut source)
    "DevMajor",  #532 (line in Coconut source)
    "DevMinor",  #533 (line in Coconut source)
    "TypeCode",  #534 (line in Coconut source)
    "Ownership",  #535 (line in Coconut source)
    "Format",  #536 (line in Coconut source)
    "GenEntryContent",  #537 (line in Coconut source)
    "GenEntry",  #538 (line in Coconut source)
    "fromFilePathToNative",  #539 (line in Coconut source)
    "fromFilePathToWindowsPath",  #540 (line in Coconut source)
    "TarPath",  #541 (line in Coconut source)
    "fromTarPathToPosixPath",  #542 (line in Coconut source)
    "fromTarPath",  #543 (line in Coconut source)
    "fromTarPathToWindowsPath",  #544 (line in Coconut source)
    "ToTarPathResult",  #545 (line in Coconut source)
    "toTarPath_",  #546 (line in Coconut source)
    "toTarPath",  #547 (line in Coconut source)
    "LinkTarget",  #548 (line in Coconut source)
    "toLinkTarget",  #549 (line in Coconut source)
    "fromLinkTargetToPosixPath",  #550 (line in Coconut source)
    "fromLinkTarget",  #551 (line in Coconut source)
    "fromLinkTargetToWindowsPath",  #552 (line in Coconut source)
    "entryPath",  #553 (line in Coconut source)
    "ordinaryFilePermissions",  #554 (line in Coconut source)
    "symbolicLinkPermission",  #555 (line in Coconut source)
    "executableFilePermissions",  #556 (line in Coconut source)
    "directoryPermissions",  #557 (line in Coconut source)
    "simpleEntry",  #558 (line in Coconut source)
    "fileEntry",  #559 (line in Coconut source)
    "symlinkEntry",  #560 (line in Coconut source)
    "directoryEntry",  #561 (line in Coconut source)
    "longLinkEntry",  #562 (line in Coconut source)
    "longSymLinkEntry",  #563 (line in Coconut source)
    "Next",  #564 (line in Coconut source)
    "Done",  #565 (line in Coconut source)
    "Fail",  #566 (line in Coconut source)
    "unfoldEntries",  #567 (line in Coconut source)
    "foldEntries",  #568 (line in Coconut source)
    "foldlEntries",  #569 (line in Coconut source)
    "mapEntries",  #570 (line in Coconut source)
    "mapEntriesNoFail",  #571 (line in Coconut source)
    "EntryContent",  #572 (line in Coconut source)
    "Entry",  #573 (line in Coconut source)
    "GenEntries",  #574 (line in Coconut source)
    "Entries",  #575 (line in Coconut source)
    "V7Format",  #576 (line in Coconut source)
    "UstarFormat",  #577 (line in Coconut source)
    "GnuFormat",  #578 (line in Coconut source)
    "NormalFile",  #579 (line in Coconut source)
    "Directory",  #580 (line in Coconut source)
    "SymbolicLink",  #581 (line in Coconut source)
    "HardLink",  #582 (line in Coconut source)
    "CharacterDevice",  #583 (line in Coconut source)
    "BlockDevice",  #584 (line in Coconut source)
    "NamedPipe",  #585 (line in Coconut source)
    "OtherEntryType",  #586 (line in Coconut source)
    "FileNameEmpty",  #587 (line in Coconut source)
    "FileNameOK",  #588 (line in Coconut source)
    "FileNameTooLong"]  #589 (line in Coconut source)
