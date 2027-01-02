#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3be2cde6

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import os as _os  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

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


class Ownership(_coconut.NamedTuple("Ownership", [("ownerName", 'str'), ("groupName", 'str'), ("ownerId", 'int'), ("groupId", 'int')])):  #34 (line in Coconut source)
    """
    data Ownership = Ownership {ownerName, groupName :: String, ownerId, groupId :: Int}
    """  #42 (line in Coconut source)


    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('ownerName', 'groupName', 'ownerId', 'groupId')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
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
    def __new__(cls,  #34 (line in Coconut source)
        ownerName: str="",  #35 (line in Coconut source)
        groupName: str="",  #36 (line in Coconut source)
        ownerId: int=0,  #37 (line in Coconut source)
        groupId: int=0):  #38 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ownerName, groupName, ownerId, groupId))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #34 (line in Coconut source)
        _field_defaults = {"ownerName": __new__.__defaults__[0], "groupName": __new__.__defaults__[1], "ownerId": __new__.__defaults__[2], "groupId": __new__.__defaults__[3]}  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ownerName', 'groupName', 'ownerId', 'groupId'))  #34 (line in Coconut source)

@deriving(Ord, Enum, Bounded)  #45 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Format'))  #46 (line in Coconut source)
class _coconut_union_Format(_coconut.union_base):  #46 (line in Coconut source)
    """
    data Format = V7Format | UstarFormat | GnuFormat
    -- UstarFormat is the one that everything can read
    """  #50 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[V7Format], _coconut.typing.Type[UstarFormat], _coconut.typing.Type[GnuFormat]], ...]]'  #46 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Format]]'  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        _coconut_union_variants = ('V7Format', 'UstarFormat', 'GnuFormat')  #46 (line in Coconut source)
class V7Format(_coconut_union_Format, _coconut.collections.namedtuple("V7Format", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class UstarFormat(_coconut_union_Format, _coconut.collections.namedtuple("UstarFormat", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class GnuFormat(_coconut_union_Format, _coconut.collections.namedtuple("GnuFormat", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)



if TYPE_CHECKING:  #46 (line in Coconut source)
    Format: _coconut.typing.TypeAlias = V7Format | UstarFormat | GnuFormat  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_union_Format.__union_variants__ = (V7Format, UstarFormat, GnuFormat)  #46 (line in Coconut source)
    _coconut_union_Format.__union__ = _coconut_union_Format  #46 (line in Coconut source)
    Format = _coconut_union_Format  #46 (line in Coconut source)

_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #79 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_GenEntryContent: 'GenEntryContent[_coconut.typing.Any, _coconut.typing.Any]'  #56 (line in Coconut source)
class _coconut_union_GenEntryContent(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #56 (line in Coconut source)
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
    """  #68 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_GenEntryContent[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #56 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GenEntryContent[_coconut.typing.Any, _coconut.typing.Any]]]'  #56 (line in Coconut source)
    else:  #56 (line in Coconut source)
        _coconut_union_variants = ('NormalFile', 'Directory', 'SymbolicLink', 'HardLink', 'CharacterDevice', 'BlockDevice', 'NamedPipe', 'OtherEntryType')  #56 (line in Coconut source)

    if TYPE_CHECKING:  #79 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[NormalFile[_coconut_typevar_C_0, _coconut_typevar_L_0], Directory[_coconut_typevar_C_0, _coconut_typevar_L_0], SymbolicLink[_coconut_typevar_C_0, _coconut_typevar_L_0], HardLink[_coconut_typevar_C_0, _coconut_typevar_L_0], CharacterDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], BlockDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], NamedPipe[_coconut_typevar_C_0, _coconut_typevar_L_0], OtherEntryType[_coconut_typevar_C_0, _coconut_typevar_L_0]], func: _coconut.typing.Callable[[_coconut_typevar_L_0], _coconut_typevar_M_0]) -> GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_M_0]:  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)

            if _coconut.isinstance(self, SymbolicLink):  #81 (line in Coconut source)
                _coconut_case_target_0 = self.target  #81 (line in Coconut source)
                return SymbolicLink(func(_coconut_case_target_0))  #81 (line in Coconut source)
            if _coconut.isinstance(self, HardLink):  #82 (line in Coconut source)
                _coconut_case_target_1 = self.target  #82 (line in Coconut source)
                return HardLink(func(_coconut_case_target_1))  #82 (line in Coconut source)
            return T.cast(T.Any, self)  #83 (line in Coconut source)


    else:  #79 (line in Coconut source)
        @_coconut_match_params('0 self, func')  #79 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #79 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #79 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #79 (line in Coconut source)
            if not _coconut_match_check_0:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #81 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #81 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, SymbolicLink):  #81 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, SymbolicLink, 'SymbolicLink', 1, data=False)  #81 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #81 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #81 (line in Coconut source)
                            _coconut_match_set_name_target = _coconut_match_temp_2[0]  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    target = _coconut_match_set_name_target  #81 (line in Coconut source)
                    func = _coconut_match_set_name_func  #81 (line in Coconut source)

                    return SymbolicLink(func(target))  #81 (line in Coconut source)

            if not _coconut_match_check_0:  #82 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #82 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #82 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, HardLink):  #82 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, HardLink, 'HardLink', 1, data=False)  #82 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #82 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #82 (line in Coconut source)
                            _coconut_match_set_name_target = _coconut_match_temp_5[0]  #82 (line in Coconut source)
                            if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                _coconut_match_check_0 = True  #82 (line in Coconut source)
                if _coconut_match_check_0:  #82 (line in Coconut source)
                    target = _coconut_match_set_name_target  #82 (line in Coconut source)
                    func = _coconut_match_set_name_func  #82 (line in Coconut source)

                    return HardLink(func(target))  #82 (line in Coconut source)

            if not _coconut_match_check_0:  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_0 = True  #83 (line in Coconut source)
                if _coconut_match_check_0:  #83 (line in Coconut source)
                    self = _coconut_match_set_name_self  #83 (line in Coconut source)

                    return T.cast(T.Any, self)  #83 (line in Coconut source)



            if _coconut_match_check_0 is False:  #79 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[M]', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #56 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GenEntryContent = _coconut.class_named(_coconut_py_str('GenEntryContent'))(_coconut_union_GenEntryContent)  #56 (line in Coconut source)
if TYPE_CHECKING:  #69 (line in Coconut source)
    class _coconut_data_fields_NormalFile(_coconut.typing.Tuple['_coconut_typevar_C_0', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #69 (line in Coconut source)
        __match_args__ = ('content', 'size')  #69 (line in Coconut source)
        def __new__(cls, content: '_coconut_typevar_C_0', size: 'int') -> 'NormalFile[_coconut_typevar_C_0, _coconut.typing.Any]':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def content(self) -> '_coconut_typevar_C_0':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def size(self) -> 'int':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    class _coconut_data_fields_NormalFile(_coconut.NamedTuple("NormalFile", [("content", '_coconut_typevar_C_0'), ("size", 'int')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #69 (line in Coconut source)
        __slots__ = ()  #69 (line in Coconut source)
class NormalFile(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_NormalFile[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('content', 'size')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        content: _coconut_typevar_C_0  #69 (line in Coconut source)
        size: int  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content, size,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content', 'size'))  #69 (line in Coconut source)
class Directory(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.collections.namedtuple("Directory", ()), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ()  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

if TYPE_CHECKING:  #71 (line in Coconut source)
    class _coconut_data_fields_SymbolicLink(_coconut.typing.Tuple['_coconut_typevar_L_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #71 (line in Coconut source)
        __match_args__ = ('target',)  #71 (line in Coconut source)
        def __new__(cls, target: '_coconut_typevar_L_0') -> 'SymbolicLink[_coconut.typing.Any, _coconut_typevar_L_0]':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
        @_coconut.property  #71 (line in Coconut source)
        def target(self) -> '_coconut_typevar_L_0':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    class _coconut_data_fields_SymbolicLink(_coconut.NamedTuple("SymbolicLink", [("target", '_coconut_typevar_L_0')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #71 (line in Coconut source)
        __slots__ = ()  #71 (line in Coconut source)
class SymbolicLink(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_SymbolicLink[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('target',)  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        target: _coconut_typevar_L_0  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (target,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('target',))  #71 (line in Coconut source)
if TYPE_CHECKING:  #72 (line in Coconut source)
    class _coconut_data_fields_HardLink(_coconut.typing.Tuple['_coconut_typevar_L_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #72 (line in Coconut source)
        __match_args__ = ('target',)  #72 (line in Coconut source)
        def __new__(cls, target: '_coconut_typevar_L_0') -> 'HardLink[_coconut.typing.Any, _coconut_typevar_L_0]':  #72 (line in Coconut source)
            raise _coconut.NotImplementedError()  #72 (line in Coconut source)
        @_coconut.property  #72 (line in Coconut source)
        def target(self) -> '_coconut_typevar_L_0':  #72 (line in Coconut source)
            raise _coconut.NotImplementedError()  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    class _coconut_data_fields_HardLink(_coconut.NamedTuple("HardLink", [("target", '_coconut_typevar_L_0')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #72 (line in Coconut source)
        __slots__ = ()  #72 (line in Coconut source)
class HardLink(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_HardLink[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('target',)  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        target: _coconut_typevar_L_0  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (target,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('target',))  #72 (line in Coconut source)
if TYPE_CHECKING:  #73 (line in Coconut source)
    class _coconut_data_fields_CharacterDevice(_coconut.typing.Tuple['int', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #73 (line in Coconut source)
        __match_args__ = ('major', 'minor')  #73 (line in Coconut source)
        def __new__(cls, major: 'int', minor: 'int') -> 'CharacterDevice[_coconut.typing.Any, _coconut.typing.Any]':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def major(self) -> 'int':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def minor(self) -> 'int':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    class _coconut_data_fields_CharacterDevice(_coconut.NamedTuple("CharacterDevice", [("major", 'int'), ("minor", 'int')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #73 (line in Coconut source)
        __slots__ = ()  #73 (line in Coconut source)
class CharacterDevice(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_CharacterDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('major', 'minor')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        major: int  #73 (line in Coconut source)
        minor: int  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (major, minor,) = _coconut.data_field_getters(2)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('major', 'minor'))  #73 (line in Coconut source)
if TYPE_CHECKING:  #74 (line in Coconut source)
    class _coconut_data_fields_BlockDevice(_coconut.typing.Tuple['int', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #74 (line in Coconut source)
        __match_args__ = ('major', 'minor')  #74 (line in Coconut source)
        def __new__(cls, major: 'int', minor: 'int') -> 'BlockDevice[_coconut.typing.Any, _coconut.typing.Any]':  #74 (line in Coconut source)
            raise _coconut.NotImplementedError()  #74 (line in Coconut source)
        @_coconut.property  #74 (line in Coconut source)
        def major(self) -> 'int':  #74 (line in Coconut source)
            raise _coconut.NotImplementedError()  #74 (line in Coconut source)
        @_coconut.property  #74 (line in Coconut source)
        def minor(self) -> 'int':  #74 (line in Coconut source)
            raise _coconut.NotImplementedError()  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    class _coconut_data_fields_BlockDevice(_coconut.NamedTuple("BlockDevice", [("major", 'int'), ("minor", 'int')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #74 (line in Coconut source)
        __slots__ = ()  #74 (line in Coconut source)
class BlockDevice(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_BlockDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('major', 'minor')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        major: int  #74 (line in Coconut source)
        minor: int  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (major, minor,) = _coconut.data_field_getters(2)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('major', 'minor'))  #74 (line in Coconut source)
class NamedPipe(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.collections.namedtuple("NamedPipe", ()), _coconut.union_variant):  #75 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

if TYPE_CHECKING:  #76 (line in Coconut source)
    class _coconut_data_fields_OtherEntryType(_coconut.typing.Tuple['str', 'bytes', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #76 (line in Coconut source)
        __match_args__ = ('code', 'content', 'size')  #76 (line in Coconut source)
        def __new__(cls, code: 'str', content: 'bytes', size: 'int') -> 'OtherEntryType[_coconut.typing.Any, _coconut.typing.Any]':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def code(self) -> 'str':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def content(self) -> 'bytes':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def size(self) -> 'int':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    class _coconut_data_fields_OtherEntryType(_coconut.NamedTuple("OtherEntryType", [("code", 'str'), ("content", 'bytes'), ("size", 'int')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_L_0]):  #76 (line in Coconut source)
        __slots__ = ()  #76 (line in Coconut source)
class OtherEntryType(_coconut_union_GenEntryContent[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut_data_fields_OtherEntryType[_coconut_typevar_C_0, _coconut_typevar_L_0], _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('code', 'content', 'size')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        code: str  #76 (line in Coconut source)
        content: bytes  #76 (line in Coconut source)
        size: int  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code, content, size,) = _coconut.data_field_getters(3)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code', 'content', 'size'))  #76 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    GenEntryContent: _coconut.typing.TypeAlias = _coconut.typing.Union[NormalFile[_coconut_typevar_C_0, _coconut_typevar_L_0], Directory[_coconut_typevar_C_0, _coconut_typevar_L_0], SymbolicLink[_coconut_typevar_C_0, _coconut_typevar_L_0], HardLink[_coconut_typevar_C_0, _coconut_typevar_L_0], CharacterDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], BlockDevice[_coconut_typevar_C_0, _coconut_typevar_L_0], NamedPipe[_coconut_typevar_C_0, _coconut_typevar_L_0], OtherEntryType[_coconut_typevar_C_0, _coconut_typevar_L_0]]  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    _coconut_union_GenEntryContent.__union_variants__ = (NormalFile, Directory, SymbolicLink, HardLink, CharacterDevice, BlockDevice, NamedPipe, OtherEntryType)  #56 (line in Coconut source)
    _coconut_union_GenEntryContent.__union__ = _coconut_union_GenEntryContent  #56 (line in Coconut source)
    GenEntryContent = _coconut_union_GenEntryContent  #56 (line in Coconut source)

_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_L_1 = _coconut.typing.TypeVar("_coconut_typevar_L_1", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #103 (line in Coconut source)
_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #106 (line in Coconut source)
if TYPE_CHECKING:  #86 (line in Coconut source)
    class _coconut_data_fields_GenEntry(_coconut.typing.Tuple['_coconut_typevar_P_0', 'GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]', 'int', 'Ownership', 'int', 'Format'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_L_1]):  #86 (line in Coconut source)
        __match_args__ = ('entryTarPath', 'entryContent', 'entryPermissions', 'entryOwnership', 'entryTime', 'entryFormat')  #86 (line in Coconut source)
        def __new__(cls,  #86 (line in Coconut source)
            entryTarPath: '_coconut_typevar_P_0',  #87 (line in Coconut source)
            entryContent: 'GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]',  #88 (line in Coconut source)
            entryPermissions: 'int',  #89 (line in Coconut source)
            entryOwnership: 'Ownership',  #90 (line in Coconut source)
            entryTime: 'int',  #91 (line in Coconut source)
            entryFormat: 'Format'):  #92 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def entryTarPath(self) -> '_coconut_typevar_P_0':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def entryContent(self) -> 'GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def entryPermissions(self) -> 'int':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def entryOwnership(self) -> 'Ownership':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def entryTime(self) -> 'int':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def entryFormat(self) -> 'Format':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    class _coconut_data_fields_GenEntry(_coconut.NamedTuple("GenEntry", [("entryTarPath", '_coconut_typevar_P_0'), ("entryContent", 'GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]'), ("entryPermissions", 'int'), ("entryOwnership", 'Ownership'), ("entryTime", 'int'), ("entryFormat", 'Format')]), _coconut.typing.Generic[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_L_1]):  #86 (line in Coconut source)
        __slots__ = ()  #86 (line in Coconut source)
class GenEntry(_coconut_data_fields_GenEntry[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_L_1], _coconut.typing.Generic[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_L_1]):  #86 (line in Coconut source)
    """
    data GenEntry content tarPath linkTarget = Entry
        {entryTarPath :: tarPath, entryContent :: GenEntryContent content linkTarget,
         entryPermissions :: Permissions, entryOwnership :: Ownership,
         entryTime :: EpochTime, entryFormat :: Format}
    -- something in an archive, and a Functor and Bifunctor over its links and
    --  its path. An Entry is one as it's written, whose content is bytes
    """  #101 (line in Coconut source)

    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('entryTarPath', 'entryContent', 'entryPermissions', 'entryOwnership', 'entryTime', 'entryFormat')  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        entryTarPath: _coconut_typevar_P_0  #86 (line in Coconut source)
        entryContent: GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1]  #86 (line in Coconut source)
        entryPermissions: int  #86 (line in Coconut source)
        entryOwnership: Ownership  #86 (line in Coconut source)
        entryTime: int  #86 (line in Coconut source)
        entryFormat: Format  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entryTarPath, entryContent, entryPermissions, entryOwnership, entryTime, entryFormat,) = _coconut.data_field_getters(6)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    def __new__(cls,  #86 (line in Coconut source)
        entryTarPath: _coconut_typevar_P_0,  #87 (line in Coconut source)
        entryContent: GenEntryContent[_coconut_typevar_C_1, _coconut_typevar_L_1],  #88 (line in Coconut source)
        entryPermissions: int=0o644,  #89 (line in Coconut source)
        entryOwnership: Ownership=Ownership(),  #90 (line in Coconut source)
        entryTime: int=0,  #91 (line in Coconut source)
        entryFormat: Format=UstarFormat()):  #92 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (entryTarPath, entryContent, entryPermissions, entryOwnership, entryTime, entryFormat))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3]}  #86 (line in Coconut source)
        _field_defaults = {"entryPermissions": __new__.__defaults__[0], "entryOwnership": __new__.__defaults__[1], "entryTime": __new__.__defaults__[2], "entryFormat": __new__.__defaults__[3]}  #86 (line in Coconut source)

    @_coconut_tco  #103 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_L_1], _coconut_typevar_M_1]) -> GenEntry[_coconut_typevar_C_1, _coconut_typevar_P_0, _coconut_typevar_M_1]:  #103 (line in Coconut source)
        return _coconut_tail_call_of(self.__bimap__)(ident, func)  #104 (line in Coconut source)


    def __bimap__(self, f: _coconut.typing.Callable[[_coconut_typevar_P_0], _coconut_typevar_Q_0], g: _coconut.typing.Callable[[_coconut_typevar_L_1], _coconut_typevar_M_2]) -> GenEntry[_coconut_typevar_C_1, _coconut_typevar_Q_0, _coconut_typevar_M_2]:  #106 (line in Coconut source)
        return T.cast(  #107 (line in Coconut source)
            T.Any,  #108 (line in Coconut source)
            self._replace(  #109 (line in Coconut source)
                entryTarPath=f(self.entryTarPath),  #110 (line in Coconut source)
                entryContent=self.entryContent.__fmap__(g)))  #111 (line in Coconut source)


    # Paths:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entryTarPath', 'entryContent', 'entryPermissions', 'entryOwnership', 'entryTime', 'entryFormat'))  #107 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def _encoded(path: str) -> bytes:  #119 (line in Coconut source)
    return _coconut_tail_call_of(path.encode)("utf-8", "surrogateescape")  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #119 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _decoded(path: bytes) -> str:  #122 (line in Coconut source)
    return _coconut_tail_call_of(path.decode)("utf-8", "surrogateescape")  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #122 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _native(path: str) -> str:  #125 (line in Coconut source)
    """A path with /s, with this system's separators."""  #126 (line in Coconut source)
    return _coconut_tail_call_of(path.replace)("/", _os.sep)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_native)  #125 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _posix(path: str) -> str:  #130 (line in Coconut source)
    """A path with this system's separators, with /s."""  #131 (line in Coconut source)
    return _coconut_tail_call_of(path.replace)(_os.sep, "/")  #132 (line in Coconut source)


#: fromFilePathToNative :: FilePath -> FilePath
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_posix)  #130 (line in Coconut source)


fromFilePathToNative = _native  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def fromFilePathToWindowsPath(path: str) -> str:  #139 (line in Coconut source)
    """
    fromFilePathToWindowsPath :: FilePath -> FilePath
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(path.replace)("/", "\\")  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFilePathToWindowsPath)  #139 (line in Coconut source)


class TarPath(_coconut.NamedTuple("TarPath", [("name", 'bytes'), ("prefix", 'bytes')])):  #146 (line in Coconut source)
    """
    data TarPath
    -- a path as it's written in an archive, in at most 100 bytes, or 155 more
    --  if they can be divided at a /. Made with toTarPath
    """  #151 (line in Coconut source)

    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('name', 'prefix')  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        name: bytes  #146 (line in Coconut source)
        prefix: bytes  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, prefix,) = _coconut.data_field_getters(2)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    def __new__(cls, name: bytes, prefix: bytes=b""):  #146 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, prefix))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #146 (line in Coconut source)
        _field_defaults = {"prefix": __new__.__defaults__[0]}  #146 (line in Coconut source)

    def __repr__(self) -> str:  #153 (line in Coconut source)
        return repr(fromTarPathToPosixPath(self))  #153 (line in Coconut source)


    def __showsPrec__(self, _: int) -> _coconut.typing.Callable[[str], str]:  #155 (line in Coconut source)
        return (_coconut_left_section(_coconut.operator.add, repr(self)))  #155 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'prefix'))  #155 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def fromTarPathToPosixPath(path: TarPath) -> str:  #158 (line in Coconut source)
    """
    fromTarPathToPosixPath :: TarPath -> FilePath
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(_decoded)(b"/".join((part for part in (path.prefix, path.name) if part)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromTarPathToPosixPath)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def fromTarPath(path: TarPath) -> str:  #165 (line in Coconut source)
    """
    fromTarPath :: TarPath -> FilePath
    -- with the separators of the system that this runs on
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(_native)(fromTarPathToPosixPath(path))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromTarPath)  #165 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def fromTarPathToWindowsPath(path: TarPath) -> str:  #173 (line in Coconut source)
    """
    fromTarPathToWindowsPath :: TarPath -> FilePath
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(fromFilePathToWindowsPath)(fromTarPathToPosixPath(path))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromTarPathToWindowsPath)  #173 (line in Coconut source)


class _coconut_union_ToTarPathResult(_coconut.union_base):  #180 (line in Coconut source)
    """
    data ToTarPathResult = FileNameEmpty | FileNameOK TarPath | FileNameTooLong TarPath
    -- FileNameTooLong has as much of the name as there's room for
    """  #184 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    if TYPE_CHECKING:  #180 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FileNameEmpty], _coconut.typing.Type[FileNameOK], _coconut.typing.Type[FileNameTooLong]], ...]]'  #180 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ToTarPathResult]]'  #180 (line in Coconut source)
    else:  #180 (line in Coconut source)
        _coconut_union_variants = ('FileNameEmpty', 'FileNameOK', 'FileNameTooLong')  #180 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ToTarPathResult = _coconut.class_named(_coconut_py_str('ToTarPathResult'))(_coconut_union_ToTarPathResult)  #180 (line in Coconut source)
class FileNameEmpty(_coconut_union_ToTarPathResult, _coconut.collections.namedtuple("FileNameEmpty", ()), _coconut.union_variant):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ()  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)

class FileNameOK(_coconut_union_ToTarPathResult, _coconut.NamedTuple("FileNameOK", [("path", 'TarPath')]), _coconut.union_variant):  #186 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ('path',)  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        path: TarPath  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #186 (line in Coconut source)
class FileNameTooLong(_coconut_union_ToTarPathResult, _coconut.NamedTuple("FileNameTooLong", [("path", 'TarPath')]), _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('path',)  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        path: TarPath  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #187 (line in Coconut source)


if TYPE_CHECKING:  #180 (line in Coconut source)
    ToTarPathResult: _coconut.typing.TypeAlias = FileNameEmpty | FileNameOK | FileNameTooLong  #180 (line in Coconut source)
else:  #180 (line in Coconut source)
    _coconut_union_ToTarPathResult.__union_variants__ = (FileNameEmpty, FileNameOK, FileNameTooLong)  #180 (line in Coconut source)
    _coconut_union_ToTarPathResult.__union__ = _coconut_union_ToTarPathResult  #180 (line in Coconut source)
    ToTarPathResult = _coconut_union_ToTarPathResult  #180 (line in Coconut source)

def _divided(path: bytes) -> _coconut.typing.Optional[TarPath]:  #190 (line in Coconut source)
    """path in two, at the first / that leaves a short enough name."""  #191 (line in Coconut source)
    ends = (i for i, c in enumerate(path) if c == 0x2F and 0 < i < len(path) - 1)  #192 (line in Coconut source)
    end = next((i for i in ends if len(path) - i - 1 <= 100), None)  #193 (line in Coconut source)
    return (  #194 (line in Coconut source)
        TarPath(path[end + 1:], path[:end]) if end is not None and end <= 155 else None)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divided)  #190 (line in Coconut source)


def toTarPath_(path: str) -> ToTarPathResult:  #199 (line in Coconut source)
    """
    toTarPath' :: FilePath -> ToTarPathResult
    -- a directory's path should end in a separator
    """  #203 (line in Coconut source)
    whole = _encoded(_posix(path))  #204 (line in Coconut source)
    if not whole:  #205 (line in Coconut source)
        return FileNameEmpty()  #206 (line in Coconut source)
    if len(whole) <= 100:  #207 (line in Coconut source)
        return FileNameOK(TarPath(whole))  #208 (line in Coconut source)
    divided = _divided(whole)  #209 (line in Coconut source)
    return (  #210 (line in Coconut source)
        FileNameTooLong(TarPath(whole[:100])) if divided is None else FileNameOK(divided))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTarPath_)  #199 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def toTarPath(isDir: bool, path: str) -> Either[str, TarPath]:  #215 (line in Coconut source)
    """
    toTarPath :: Bool -> FilePath -> Either String TarPath
    -- True if it's a directory's, whose name has to end in a separator
    """  #219 (line in Coconut source)
    whole = path + _os.sep if isDir and not path.endswith(("/", _os.sep)) else path  #220 (line in Coconut source)
    _coconut_case_match_to_0 = toTarPath_(whole)  #221 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #222 (line in Coconut source)
    if TYPE_CHECKING:  #222 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #222 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, FileNameEmpty):  #222 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is FileNameEmpty and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, FileNameEmpty, 'FileNameEmpty', 0)  #222 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #222 (line in Coconut source)
            _coconut_case_match_check_0 = True  #222 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #222 (line in Coconut source)
        return _coconut_tail_call_of(Left)("File name empty")  #222 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #223 (line in Coconut source)
        if TYPE_CHECKING:  #223 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #223 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #223 (line in Coconut source)
            found = _coconut.unmatched  #223 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FileNameOK):  #223 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is FileNameOK and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, FileNameOK, 'FileNameOK', 1)  #223 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #223 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_7[0]  #223 (line in Coconut source)
                _coconut_case_match_check_0 = True  #223 (line in Coconut source)
        if _coconut_case_match_check_0:  #223 (line in Coconut source)
            found = _coconut_match_set_name_found  #223 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #223 (line in Coconut source)
            return _coconut_tail_call_of(Right)(found)  #223 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #224 (line in Coconut source)
        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #224 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FileNameTooLong):  #224 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is FileNameTooLong and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, FileNameTooLong, 'FileNameTooLong', 1)  #224 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #224 (line in Coconut source)
                _coconut_case_match_check_0 = True  #224 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #224 (line in Coconut source)
            return _coconut_tail_call_of(Left)("File name too long: " + whole)  #224 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #221 (line in Coconut source)
        if TYPE_CHECKING:  #221 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #221 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, FileNameEmpty) or _coconut.isinstance(_coconut_case_match_to_0, FileNameOK) or _coconut.isinstance(_coconut_case_match_to_0, FileNameTooLong):  #221 (line in Coconut source)
                _coconut.match_already_handled()  #221 (line in Coconut source)
            else:  #221 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #221 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #221 (line in Coconut source)

    raise _coconut_MatchError('return match toTarPath_(whole):', _coconut_case_match_to_0)  #221 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTarPath)  #215 (line in Coconut source)


class LinkTarget(_coconut.NamedTuple("LinkTarget", [("target", 'bytes')])):  #227 (line in Coconut source)
    """
    data LinkTarget
    -- what a link is to, in at most 100 bytes. Made with toLinkTarget
    """  #231 (line in Coconut source)


    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ('target',)  #227 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        target: bytes  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (target,) = _coconut.data_field_getters(1)  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('target',))  #227 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def toLinkTarget(path: str) -> Maybe[LinkTarget]:  #234 (line in Coconut source)
    """
    toLinkTarget :: FilePath -> Maybe LinkTarget
    -- Nothing if it's absolute or too long
    """  #238 (line in Coconut source)
    # (isabs says that /a isn't on Windows, where its drive is missing)
    if path[:1] in ("/", _os.sep) or _os.path.isabs(path) or len(_encoded(path)) > 100:  #242 (line in Coconut source)
        return nothing  #240 (line in Coconut source)
    return _coconut_tail_call_of(Just)(LinkTarget(_encoded(_posix(path))))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLinkTarget)  #234 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def fromLinkTargetToPosixPath(link: LinkTarget) -> str:  #249 (line in Coconut source)
    """
    fromLinkTargetToPosixPath :: LinkTarget -> FilePath
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(_decoded)(link.target)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLinkTargetToPosixPath)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def fromLinkTarget(link: LinkTarget) -> str:  #256 (line in Coconut source)
    """
    fromLinkTarget :: LinkTarget -> FilePath
    -- with the separators of the system that this runs on
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(_native)(fromLinkTargetToPosixPath(link))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLinkTarget)  #256 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def fromLinkTargetToWindowsPath(link: LinkTarget) -> str:  #264 (line in Coconut source)
    """
    fromLinkTargetToWindowsPath :: LinkTarget -> FilePath
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(fromFilePathToWindowsPath)(fromLinkTargetToPosixPath(link))  #268 (line in Coconut source)


#: type EntryContent = GenEntryContent ByteString LinkTarget
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLinkTargetToWindowsPath)  #264 (line in Coconut source)


if TYPE_CHECKING:  #272 (line in Coconut source)
    EntryContent = _coconut.TypeAliasType("EntryContent", 'GenEntryContent[bytes, LinkTarget]')  # type: _coconut.typing.TypeAlias  #272 (line in Coconut source)
else:  #272 (line in Coconut source)
    EntryContent = _coconut_type_alias('EntryContent', 'GenEntryContent[bytes, LinkTarget]', _coconut.globals())  #272 (line in Coconut source)


#: type Entry = GenEntry ByteString TarPath LinkTarget
if TYPE_CHECKING:  #275 (line in Coconut source)
    Entry = _coconut.TypeAliasType("Entry", 'GenEntry[bytes, TarPath, LinkTarget]')  # type: _coconut.typing.TypeAlias  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    Entry = _coconut_type_alias('Entry', 'GenEntry[bytes, TarPath, LinkTarget]', _coconut.globals())  #275 (line in Coconut source)



@_coconut_tco  #278 (line in Coconut source)
def entryPath(entry: GenEntry[T.Any, TarPath, T.Any]) -> str:  #278 (line in Coconut source)
    """
    entryPath :: GenEntry content TarPath linkTarget -> FilePath
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(fromTarPath)(entry.entryTarPath)  #282 (line in Coconut source)


# Making entries:

#: ordinaryFilePermissions, symbolicLinkPermission, executableFilePermissions, directoryPermissions :: Permissions
if not TYPE_CHECKING: _coconut_lazy_annotate_def(entryPath)  #278 (line in Coconut source)


ordinaryFilePermissions = 0o644  #288 (line in Coconut source)
symbolicLinkPermission = 0o777  #289 (line in Coconut source)
executableFilePermissions = 0o755  #290 (line in Coconut source)
directoryPermissions = 0o755  #291 (line in Coconut source)


if TYPE_CHECKING:  #294 (line in Coconut source)
    def _permissions(content: GenEntryContent[T.Any, T.Any]) -> int:  #294 (line in Coconut source)
        """What the permissions of new content are."""  #294 (line in Coconut source)

        if _coconut.isinstance(content, Directory):  #297 (line in Coconut source)
            return directoryPermissions  #297 (line in Coconut source)
        if _coconut.isinstance(content, SymbolicLink):  #298 (line in Coconut source)
            return symbolicLinkPermission  #298 (line in Coconut source)
        return ordinaryFilePermissions  #299 (line in Coconut source)


else:  #294 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'GenEntryContent[T.Any, T.Any]', "return": 'int'})  #294 (line in Coconut source)
    def _permissions(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #294 (line in Coconut source)
        """What the permissions of new content are."""  #294 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #294 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #294 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #294 (line in Coconut source)
        if not _coconut_match_check_1:  #297 (line in Coconut source)
            if _coconut_match_args_len == 1:  #297 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #297 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Directory):  #297 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Directory and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, Directory, 'Directory', 0)  #297 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #297 (line in Coconut source)
                        if not _coconut_match_kwargs:  #297 (line in Coconut source)
                            _coconut_match_check_1 = True  #297 (line in Coconut source)
            if _coconut_match_check_1:  #297 (line in Coconut source)

                return directoryPermissions  #297 (line in Coconut source)

        if not _coconut_match_check_1:  #298 (line in Coconut source)
            if _coconut_match_args_len == 1:  #298 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #298 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, SymbolicLink):  #298 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is SymbolicLink and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, SymbolicLink, 'SymbolicLink', 1)  #298 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #298 (line in Coconut source)
                        if not _coconut_match_kwargs:  #298 (line in Coconut source)
                            _coconut_match_check_1 = True  #298 (line in Coconut source)
            if _coconut_match_check_1:  #298 (line in Coconut source)

                return symbolicLinkPermission  #298 (line in Coconut source)

        if not _coconut_match_check_1:  #299 (line in Coconut source)
            if _coconut_match_args_len == 1:  #299 (line in Coconut source)
                if not _coconut_match_kwargs:  #299 (line in Coconut source)
                    _coconut_match_check_1 = True  #299 (line in Coconut source)
            if _coconut_match_check_1:  #299 (line in Coconut source)

                return ordinaryFilePermissions  #299 (line in Coconut source)



        if _coconut_match_check_1 is False:  #294 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _permissions', _coconut_match_args, _coconut_match_kwargs)  #294 (line in Coconut source)




_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #302 (line in Coconut source)
_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #302 (line in Coconut source)
_coconut_typevar_L_2 = _coconut.typing.TypeVar("_coconut_typevar_L_2", infer_variance=True)  #302 (line in Coconut source)

def simpleEntry(path: _coconut_typevar_P_1, content: GenEntryContent[_coconut_typevar_C_2, _coconut_typevar_L_2]) -> GenEntry[_coconut_typevar_C_2, _coconut_typevar_P_1, _coconut_typevar_L_2]:  #302 (line in Coconut source)
    """
    simpleEntry :: tarPath -> GenEntryContent content linkTarget -> GenEntry content tarPath linkTarget
    -- with the usual permissions, no owner, and no time
    """  #306 (line in Coconut source)
    return GenEntry(path, content, _permissions(content))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleEntry)  #302 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #310 (line in Coconut source)

@_coconut_tco  #313 (line in Coconut source)
def fileEntry(path: _coconut_typevar_P_2, content: bytes) -> GenEntry[bytes, _coconut_typevar_P_2, T.Any]:  #310 (line in Coconut source)
    """
    fileEntry :: tarPath -> ByteString -> GenEntry ByteString tarPath linkTarget
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(simpleEntry)(path, NormalFile(content, len(content)))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileEntry)  #310 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #317 (line in Coconut source)
_coconut_typevar_L_3 = _coconut.typing.TypeVar("_coconut_typevar_L_3", infer_variance=True)  #317 (line in Coconut source)

@_coconut_tco  #320 (line in Coconut source)
def symlinkEntry(path: _coconut_typevar_P_3, target: _coconut_typevar_L_3) -> GenEntry[T.Any, _coconut_typevar_P_3, _coconut_typevar_L_3]:  #317 (line in Coconut source)
    """
    symlinkEntry :: tarPath -> linkTarget -> GenEntry content tarPath linkTarget
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(simpleEntry)(path, SymbolicLink(target))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symlinkEntry)  #317 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #324 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def directoryEntry(path: _coconut_typevar_P_4) -> GenEntry[T.Any, _coconut_typevar_P_4, T.Any]:  #324 (line in Coconut source)
    """
    directoryEntry :: tarPath -> GenEntry content tarPath linkTarget
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(simpleEntry)(path, Directory())  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(directoryEntry)  #324 (line in Coconut source)


def _long_entry(code: str, path: str) -> GenEntry[T.Any, TarPath, T.Any]:  #331 (line in Coconut source)
    content = _encoded(_posix(path))  #332 (line in Coconut source)
    return GenEntry(  #333 (line in Coconut source)
        TarPath(b"././@LongLink"),  #334 (line in Coconut source)
        OtherEntryType(code, content, len(content)),  #335 (line in Coconut source)
        entryFormat=GnuFormat())  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_long_entry)  #331 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def longLinkEntry(path: str) -> GenEntry[T.Any, TarPath, T.Any]:  #340 (line in Coconut source)
    """
    longLinkEntry :: FilePath -> GenEntry content TarPath linkTarget
    -- an entry with the path of the next one, which GNU's tar reads
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(_long_entry)("L", path)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(longLinkEntry)  #340 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def longSymLinkEntry(target: str) -> GenEntry[T.Any, TarPath, T.Any]:  #348 (line in Coconut source)
    """
    longSymLinkEntry :: FilePath -> GenEntry content TarPath linkTarget
    -- an entry with what the next one is a link to, which GNU's tar reads
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(_long_entry)("K", target)  #353 (line in Coconut source)


# Sequences of entries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(longSymLinkEntry)  #348 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #359 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #359 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #362 (line in Coconut source)
class _Entries(_coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_E_0]):  #359 (line in Coconut source)
    """What GenEntries' types have in common."""  #360 (line in Coconut source)

    @_coconut_tco  #362 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut_typevar_F_0]) -> GenEntries[_coconut_typevar_X_0, _coconut_typevar_F_0]:  #362 (line in Coconut source)
        return _coconut_tail_call_of(_with_end)(lambda: Done(), _coconut_forward_compose(func, Fail), self)  #363 (line in Coconut source)


    @_coconut_tco  #365 (line in Coconut source)
    def __mappend__(self, other: GenEntries[_coconut_typevar_X_0, _coconut_typevar_E_0]) -> GenEntries[_coconut_typevar_X_0, _coconut_typevar_E_0]:  #365 (line in Coconut source)
        return _coconut_tail_call_of(_with_end)(lambda: other, Fail, self)  #366 (line in Coconut source)


    @staticmethod  #368 (line in Coconut source)
    def __mempty__() -> T.Any:  #369 (line in Coconut source)
        return Done()  #369 (line in Coconut source)


    def __iter__(self) -> T.Iterator[_coconut_typevar_X_0]:  #371 (line in Coconut source)
        return iter(unfold(_each_entry, const(self)))  #371 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #373 (line in Coconut source)
        return (_coconut.isinstance)(other, _Entries) and _as_list(self) == _as_list(other)  #374 (line in Coconut source)


    def __hash__(self) -> int:  #376 (line in Coconut source)
        return hash(tuple(_as_list(self)))  #376 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #376 (line in Coconut source)

_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #379 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #379 (line in Coconut source)
class Next(_Entries[_coconut_typevar_X_1, _coconut_typevar_E_1], _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_E_1]):  #379 (line in Coconut source)
    """Next :: GenEntry content tarPath linkTarget -> (() -> GenEntries content tarPath linkTarget e) -> GenEntries content tarPath linkTarget e"""  #380 (line in Coconut source)

    __match_args__ = ("entry", "rest")  #382 (line in Coconut source)

    def __init__(self, entry: _coconut_typevar_X_1, rest: _coconut.typing.Callable[[], GenEntries[_coconut_typevar_X_1, _coconut_typevar_E_1]]) -> None:  #384 (line in Coconut source)
        self.entry: _coconut_typevar_X_1 = entry  #385 (line in Coconut source)
        self.rest: _coconut.typing.Callable[[], GenEntries[_coconut_typevar_X_1, _coconut_typevar_E_1]] = rest  #386 (line in Coconut source)


    def __repr__(self) -> str:  #388 (line in Coconut source)
        return f"Next({self.entry!r}, ...)"  #388 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #388 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #388 (line in Coconut source)

_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #391 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #391 (line in Coconut source)
class Done(_Entries[_coconut_typevar_X_2, _coconut_typevar_E_2], _coconut.typing.Generic[_coconut_typevar_X_2, _coconut_typevar_E_2]):  #391 (line in Coconut source)
    """Done :: GenEntries content tarPath linkTarget e"""  #392 (line in Coconut source)

    __match_args__ = ()  #394 (line in Coconut source)

    def __repr__(self) -> str:  #396 (line in Coconut source)
        return "Done()"  #396 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #396 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #396 (line in Coconut source)

_coconut_typevar_X_3 = _coconut.typing.TypeVar("_coconut_typevar_X_3", infer_variance=True)  #399 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #399 (line in Coconut source)
class Fail(_Entries[_coconut_typevar_X_3, _coconut_typevar_E_3], _coconut.typing.Generic[_coconut_typevar_X_3, _coconut_typevar_E_3]):  #399 (line in Coconut source)
    """Fail :: e -> GenEntries content tarPath linkTarget e"""  #400 (line in Coconut source)

    __match_args__ = ("error",)  #402 (line in Coconut source)

    def __init__(self, error: _coconut_typevar_E_3) -> None:  #404 (line in Coconut source)
        self.error: _coconut_typevar_E_3 = error  #405 (line in Coconut source)


    def __repr__(self) -> str:  #407 (line in Coconut source)
        return f"Fail({self.error!r})"  #407 (line in Coconut source)


    #: data GenEntries content tarPath linkTarget e
    #:   = Next (GenEntry content tarPath linkTarget) (GenEntries content tarPath linkTarget e)
    #:   | Done
    #:   | Fail e
    #: -- a lazy list of entries, that can end with an error. Here X is the type of
    #: --  its entries, and what comes after one is a function of nothing, so that
    #: --  an archive can be read as it's used. A for loop or a comprehension goes
    #: --  over the entries, and raises the error; it's a Functor over the error,
    #: --  and a Monoid

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #407 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #407 (line in Coconut source)

_coconut_typevar_X_4 = _coconut.typing.TypeVar("_coconut_typevar_X_4", infer_variance=True)  #419 (line in Coconut source)
_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #419 (line in Coconut source)
if TYPE_CHECKING:  #419 (line in Coconut source)
    GenEntries = _coconut.TypeAliasType("GenEntries", '_coconut.typing.Union[Next[_coconut_typevar_X_4, _coconut_typevar_E_4], Done[_coconut_typevar_X_4, _coconut_typevar_E_4], Fail[_coconut_typevar_X_4, _coconut_typevar_E_4]]', type_params=(_coconut_typevar_X_4, _coconut_typevar_E_4,))  # type: _coconut.typing.TypeAlias  #419 (line in Coconut source)
else:  #419 (line in Coconut source)
    GenEntries = _coconut_type_alias('GenEntries', '_coconut.typing.Union[Next[_coconut_typevar_X_4, _coconut_typevar_E_4], Done[_coconut_typevar_X_4, _coconut_typevar_E_4], Fail[_coconut_typevar_X_4, _coconut_typevar_E_4]]', _coconut.globals(), None, None, (_coconut_typevar_X_4, _coconut_typevar_E_4,))  #419 (line in Coconut source)



if TYPE_CHECKING:  #422 (line in Coconut source)
    @_coconut_tco  #422 (line in Coconut source)
    def _exception_in(error: T.Any) -> BaseException:  #422 (line in Coconut source)
        """What to raise for an error, which may be in an Either."""  #422 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #425 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #426 (line in Coconut source)
        if _coconut.isinstance(error, Left):  #425 (line in Coconut source)
            _coconut_case_e_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(error))[0]  #425 (line in Coconut source)
            return _exception_in(_coconut_case_e_0)  #425 (line in Coconut source)
        if _coconut.isinstance(error, Right):  #426 (line in Coconut source)
            _coconut_case_e_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(error))[0]  #426 (line in Coconut source)
            return _exception_in(_coconut_case_e_1)  #426 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(BaseException, _coconut.typing.cast(BaseException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #427 (line in Coconut source)
        if _coconut.is_instance(error, _coconut_case_instance_0):  #427 (line in Coconut source)
            _coconut_case_e_2 = error  #427 (line in Coconut source)
            return _coconut_case_e_2  #427 (line in Coconut source)
        _coconut_case_e_3 = error  #428 (line in Coconut source)
        return ValueError(_coconut_case_e_3)  #428 (line in Coconut source)


else:  #422 (line in Coconut source)
    @_coconut_tco  #422 (line in Coconut source)
    @_coconut_match_params('1 error', {"error": 'T.Any', "return": 'BaseException'})  #422 (line in Coconut source)
    def _exception_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #422 (line in Coconut source)
        """What to raise for an error, which may be in an Either."""  #422 (line in Coconut source)
        while True:  #422 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #422 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #422 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #422 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #422 (line in Coconut source)
            if not _coconut_match_check_2:  #425 (line in Coconut source)
                if _coconut_match_args_len == 1:  #425 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #425 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #425 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  # type: _coconut_matched_fields  #425 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #425 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_14[0]  #425 (line in Coconut source)
                            if not _coconut_match_kwargs:  #425 (line in Coconut source)
                                _coconut_match_check_2 = True  #425 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #425 (line in Coconut source)
                            _coconut_match_check_2 = None  #425 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_13, Left, 'Left', 1, ())  #425 (line in Coconut source)
                if _coconut_match_check_2:  #425 (line in Coconut source)
                    e = _coconut_match_set_name_e  #425 (line in Coconut source)

                    try:  #425 (line in Coconut source)
                        _coconut_tre_check_0 = _exception_in is _coconut_recursive_func_0  #425 (line in Coconut source)
                    except _coconut.NameError:  #425 (line in Coconut source)
                        _coconut_tre_check_0 = False  #425 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #425 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (e,), {}  #425 (line in Coconut source)
                        continue  #425 (line in Coconut source)
                    else:  #425 (line in Coconut source)
                        return _coconut_tail_call_of(_exception_in)(e)  #425 (line in Coconut source)


            if not _coconut_match_check_2:  #426 (line in Coconut source)
                if _coconut_match_args_len == 1:  #426 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #426 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #426 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Right, 'Right', 1)  # type: _coconut_matched_fields  #426 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #426 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_16[0]  #426 (line in Coconut source)
                            if not _coconut_match_kwargs:  #426 (line in Coconut source)
                                _coconut_match_check_2 = True  #426 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #426 (line in Coconut source)
                            _coconut_match_check_2 = None  #426 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, Right, 'Right', 1, ())  #426 (line in Coconut source)
                if _coconut_match_check_2:  #426 (line in Coconut source)
                    e = _coconut_match_set_name_e  #426 (line in Coconut source)

                    try:  #426 (line in Coconut source)
                        _coconut_tre_check_0 = _exception_in is _coconut_recursive_func_0  #426 (line in Coconut source)
                    except _coconut.NameError:  #426 (line in Coconut source)
                        _coconut_tre_check_0 = False  #426 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #426 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (e,), {}  #426 (line in Coconut source)
                        continue  #426 (line in Coconut source)
                    else:  #426 (line in Coconut source)
                        return _coconut_tail_call_of(_exception_in)(e)  #426 (line in Coconut source)


            if not _coconut_match_check_2:  #427 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #427 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #427 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #427 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_17, BaseException):  #427 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_17  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_2 = True  #427 (line in Coconut source)
                if _coconut_match_check_2:  #427 (line in Coconut source)
                    e = _coconut_match_set_name_e  #427 (line in Coconut source)

                    return e  #427 (line in Coconut source)

            if not _coconut_match_check_2:  #428 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #428 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #428 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #428 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_18  #428 (line in Coconut source)
                    if not _coconut_match_kwargs:  #428 (line in Coconut source)
                        _coconut_match_check_2 = True  #428 (line in Coconut source)
                if _coconut_match_check_2:  #428 (line in Coconut source)
                    e = _coconut_match_set_name_e  #428 (line in Coconut source)

                    return _coconut_tail_call_of(ValueError)(e)  #428 (line in Coconut source)



            if not _coconut_match_check_2:  #422 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _exception_in', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #422 (line in Coconut source)
            return None  #422 (line in Coconut source)

    _coconut_recursive_func_0 = _exception_in  #422 (line in Coconut source)



def _each_entry(state: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #431 (line in Coconut source)
    _coconut_case_match_to_1 = state()  #432 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #433 (line in Coconut source)
    if TYPE_CHECKING:  #433 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #433 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut.unmatched  #433 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #433 (line in Coconut source)
        entry = _coconut.unmatched  #433 (line in Coconut source)
        rest = _coconut.unmatched  #433 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Next):  #433 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_1, Next, 'Next', 2)  # type: _coconut_matched_fields  #433 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #433 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_19[0]  #433 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_19[1]  #433 (line in Coconut source)
            _coconut_case_match_check_1 = True  #433 (line in Coconut source)
    if _coconut_case_match_check_1:  #433 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #433 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #433 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #433 (line in Coconut source)
        return (entry, rest)  #434 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #435 (line in Coconut source)
        if TYPE_CHECKING:  #435 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #435 (line in Coconut source)
            _coconut_match_set_name_error = _coconut.unmatched  #435 (line in Coconut source)
            error = _coconut.unmatched  #435 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Fail):  #435 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_1, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #435 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #435 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_20[0]  #435 (line in Coconut source)
                _coconut_case_match_check_1 = True  #435 (line in Coconut source)
        if _coconut_case_match_check_1:  #435 (line in Coconut source)
            error = _coconut_match_set_name_error  #435 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #435 (line in Coconut source)
            raise _exception_in(error)  #436 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #437 (line in Coconut source)
        return None  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_entry)  #431 (line in Coconut source)


def _each_item(state: T.Any) -> T.Any:  #441 (line in Coconut source)
    if state is None:  #442 (line in Coconut source)
        return None  #443 (line in Coconut source)
    _coconut_case_match_to_2 = state()  #444 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #445 (line in Coconut source)
    if TYPE_CHECKING:  #445 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #445 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut.unmatched  #445 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #445 (line in Coconut source)
        entry = _coconut.unmatched  #445 (line in Coconut source)
        rest = _coconut.unmatched  #445 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Next):  #445 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_2, Next, 'Next', 2)  # type: _coconut_matched_fields  #445 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #445 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_21[0]  #445 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_21[1]  #445 (line in Coconut source)
            _coconut_case_match_check_2 = True  #445 (line in Coconut source)
    if _coconut_case_match_check_2:  #445 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #445 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #445 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #445 (line in Coconut source)
        return (entry, rest)  #446 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #447 (line in Coconut source)
        if TYPE_CHECKING:  #447 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #447 (line in Coconut source)
            _coconut_match_set_name_error = _coconut.unmatched  #447 (line in Coconut source)
            error = _coconut.unmatched  #447 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Fail):  #447 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_2, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #447 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #447 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_22[0]  #447 (line in Coconut source)
                _coconut_case_match_check_2 = True  #447 (line in Coconut source)
        if _coconut_case_match_check_2:  #447 (line in Coconut source)
            error = _coconut_match_set_name_error  #447 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #447 (line in Coconut source)
            return ((Fail, error), None)  #448 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #449 (line in Coconut source)
        return None  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_item)  #441 (line in Coconut source)


def _as_list(entries: T.Any) -> T.List[T.Any]:  #453 (line in Coconut source)
    """The entries, and then the error, if that's how they end."""  #454 (line in Coconut source)
    return list(unfold(_each_item, const(entries)))  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_list)  #453 (line in Coconut source)


def _next(entry: T.Any, rest: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #458 (line in Coconut source)
    """Next, whose rest is only found once."""  #459 (line in Coconut source)
    return Next(entry, memoize(1)(rest))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #458 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def _with_end(done: _coconut.typing.Callable[[], T.Any], failed: _coconut.typing.Callable[[T.Any], T.Any], entries: T.Any) -> T.Any:  #463 (line in Coconut source)
    """The entries, but with something else at the end."""  #464 (line in Coconut source)
    _coconut_case_match_to_3 = entries  #465 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #466 (line in Coconut source)
    if TYPE_CHECKING:  #466 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #466 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut.unmatched  #466 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #466 (line in Coconut source)
        entry = _coconut.unmatched  #466 (line in Coconut source)
        rest = _coconut.unmatched  #466 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Next):  #466 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_3, Next, 'Next', 2)  # type: _coconut_matched_fields  #466 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #466 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_23[0]  #466 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_23[1]  #466 (line in Coconut source)
            _coconut_case_match_check_3 = True  #466 (line in Coconut source)
    if _coconut_case_match_check_3:  #466 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #466 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #466 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #466 (line in Coconut source)
        return _coconut_tail_call_of(_next)(entry, lambda: _with_end(done, failed, rest()))  #466 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #467 (line in Coconut source)
        if TYPE_CHECKING:  #467 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #467 (line in Coconut source)
            _coconut_match_set_name_error = _coconut.unmatched  #467 (line in Coconut source)
            error = _coconut.unmatched  #467 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Fail):  #467 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_3, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #467 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #467 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_24[0]  #467 (line in Coconut source)
                _coconut_case_match_check_3 = True  #467 (line in Coconut source)
        if _coconut_case_match_check_3:  #467 (line in Coconut source)
            error = _coconut_match_set_name_error  #467 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #467 (line in Coconut source)
            return _coconut_tail_call_of(failed)(error)  #467 (line in Coconut source)
    return _coconut_tail_call_of(done)()  #468 (line in Coconut source)


#: type Entries e = GenEntries ByteString TarPath LinkTarget e
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_end)  #463 (line in Coconut source)


_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #472 (line in Coconut source)
if TYPE_CHECKING:  #472 (line in Coconut source)
    Entries = _coconut.TypeAliasType("Entries", 'GenEntries[Entry, _coconut_typevar_E_5]', type_params=(_coconut_typevar_E_5,))  # type: _coconut.typing.TypeAlias  #472 (line in Coconut source)
else:  #472 (line in Coconut source)
    Entries = _coconut_type_alias('Entries', 'GenEntries[Entry, _coconut_typevar_E_5]', _coconut.globals(), None, None, (_coconut_typevar_E_5,))  #472 (line in Coconut source)



_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #475 (line in Coconut source)
_coconut_typevar_X_5 = _coconut.typing.TypeVar("_coconut_typevar_X_5", infer_variance=True)  #475 (line in Coconut source)
_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #475 (line in Coconut source)

@_coconut_tco  #482 (line in Coconut source)
def unfoldEntries(  #475 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_S_0], Either[_coconut_typevar_E_6, Maybe[(_coconut.typing.Tuple[_coconut_typevar_X_5, _coconut_typevar_S_0])]]],  #476 (line in Coconut source)
    x:  #477 (line in Coconut source)
    _coconut_typevar_S_0) -> GenEntries[_coconut_typevar_X_5, _coconut_typevar_E_6]:  #478 (line in Coconut source)
    """
    unfoldEntries :: (a -> Either e (Maybe (GenEntry content tarPath linkTarget, a))) -> a -> GenEntries content tarPath linkTarget e
    -- func is called again as each entry is needed
    """  #482 (line in Coconut source)
    _coconut_case_match_to_4 = func(x)  #483 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #484 (line in Coconut source)
    if TYPE_CHECKING:  #484 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #484 (line in Coconut source)
        _coconut_match_set_name_error = _coconut.unmatched  #484 (line in Coconut source)
        error = _coconut.unmatched  #484 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #484 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #484 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #484 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_match_temp_25[0]  #484 (line in Coconut source)
            _coconut_case_match_check_4 = True  #484 (line in Coconut source)
    if _coconut_case_match_check_4:  #484 (line in Coconut source)
        error = _coconut_match_set_name_error  #484 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #484 (line in Coconut source)
        return Fail(error)  #484 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #485 (line in Coconut source)
        if TYPE_CHECKING:  #485 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #485 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut.unmatched  #485 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #485 (line in Coconut source)
            entry = _coconut.unmatched  #485 (line in Coconut source)
            y = _coconut.unmatched  #485 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #485 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #485 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #485 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_temp_26[0]  #485 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #485 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Just, 'Just', 1)  # type: _coconut_matched_fields  #485 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #485 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28[0]  #485 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) == 2):  #485 (line in Coconut source)
                            _coconut_match_set_name_entry = _coconut_match_temp_29[0]  #485 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_29[1]  #485 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #485 (line in Coconut source)
        if _coconut_case_match_check_4:  #485 (line in Coconut source)
            entry = _coconut_match_set_name_entry  #485 (line in Coconut source)
            y = _coconut_match_set_name_y  #485 (line in Coconut source)
        if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #485 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right(Just((entry, y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #485 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #485 (line in Coconut source)
            return _coconut_tail_call_of(_next)(entry, lambda: unfoldEntries(func, y))  #485 (line in Coconut source)
    return Done()  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldEntries)  #475 (line in Coconut source)


_coconut_typevar_X_6 = _coconut.typing.TypeVar("_coconut_typevar_X_6", infer_variance=True)  #489 (line in Coconut source)
_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #489 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #489 (line in Coconut source)

@_coconut_tco  #498 (line in Coconut source)
def foldEntries(  #489 (line in Coconut source)
    next_: _coconut.typing.Callable[[_coconut_typevar_X_6, _coconut_typevar_R_0], _coconut_typevar_R_0],  #490 (line in Coconut source)
    done: _coconut_typevar_R_0,  #491 (line in Coconut source)
    fail: _coconut.typing.Callable[[_coconut_typevar_E_7], _coconut_typevar_R_0],  #492 (line in Coconut source)
    entries: GenEntries[_coconut_typevar_X_6, _coconut_typevar_E_7]) -> _coconut_typevar_R_0:  #493 (line in Coconut source)
    """
    foldEntries :: (GenEntry content tarPath linkTarget -> a -> a) -> a -> (e -> a) -> GenEntries content tarPath linkTarget e -> a
    -- from the last entry to the first
    """  #498 (line in Coconut source)
    _coconut_case_match_to_5 = foldlEntries(lambda seen, entry: (entry, seen), T.cast(T.Any, None), entries)  #499 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #500 (line in Coconut source)
    if TYPE_CHECKING:  #500 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #500 (line in Coconut source)
        _coconut_match_set_name_error = _coconut.unmatched  #500 (line in Coconut source)
        _coconut_match_set_name_seen = _coconut.unmatched  #500 (line in Coconut source)
        error = _coconut.unmatched  #500 (line in Coconut source)
        seen = _coconut.unmatched  #500 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #500 (line in Coconut source)
        _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #500 (line in Coconut source)
        if _coconut_match_temp_30 is not None:  #500 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_temp_30[0]  #500 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 2):  #500 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_31[0]  #500 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_31[1]  #500 (line in Coconut source)
                _coconut_case_match_check_5 = True  #500 (line in Coconut source)
    if _coconut_case_match_check_5:  #500 (line in Coconut source)
        error = _coconut_match_set_name_error  #500 (line in Coconut source)
        seen = _coconut_match_set_name_seen  #500 (line in Coconut source)
    if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #500 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((error, seen))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #500 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #500 (line in Coconut source)
        return _coconut_tail_call_of(_unwound)(next_, fail(error), seen)  #500 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #501 (line in Coconut source)
        if TYPE_CHECKING:  #501 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #501 (line in Coconut source)
            _coconut_match_set_name_seen = _coconut.unmatched  #501 (line in Coconut source)
            seen = _coconut.unmatched  #501 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #501 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #501 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #501 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_32[0]  #501 (line in Coconut source)
                _coconut_case_match_check_5 = True  #501 (line in Coconut source)
        if _coconut_case_match_check_5:  #501 (line in Coconut source)
            seen = _coconut_match_set_name_seen  #501 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #501 (line in Coconut source)
            return _coconut_tail_call_of(_unwound)(next_, done, seen)  #501 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #499 (line in Coconut source)
        if TYPE_CHECKING:  #499 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #499 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #499 (line in Coconut source)
                _coconut.match_already_handled()  #499 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #499 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #499 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_match_to_5))[0]  #499 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #499 (line in Coconut source)
                    _coconut.match_already_handled()  #499 (line in Coconut source)
                else:  #499 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #499 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #499 (line in Coconut source)
            else:  #499 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #499 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #499 (line in Coconut source)

    raise _coconut_MatchError('match foldlEntries((seen, entry) => (entry, seen), T.cast(T.Any, None), entries):', _coconut_case_match_to_5)  #499 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldEntries)  #489 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def _unwound(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], result: T.Any, seen: T.Any) -> T.Any:  #504 (line in Coconut source)
    while True:  #504 (line in Coconut source)
        if seen is None:  #505 (line in Coconut source)
            return result  #506 (line in Coconut source)
        entry, before = seen  #507 (line in Coconut source)
        try:  #508 (line in Coconut source)
            _coconut_tre_check_0 = _unwound is _coconut_recursive_func_1  #508 (line in Coconut source)
        except _coconut.NameError:  #508 (line in Coconut source)
            _coconut_tre_check_0 = False  #508 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #508 (line in Coconut source)
            (func, result, seen,) = (func, func(entry, result), before,)  #508 (line in Coconut source)
            continue  #508 (line in Coconut source)
        else:  #508 (line in Coconut source)
            return _coconut_tail_call_of(_unwound)(func, func(entry, result), before)  #508 (line in Coconut source)
        return None  #504 (line in Coconut source)


_coconut_recursive_func_1 = _unwound  #504 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwound)  #504 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #511 (line in Coconut source)
_coconut_typevar_X_7 = _coconut.typing.TypeVar("_coconut_typevar_X_7", infer_variance=True)  #511 (line in Coconut source)
_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #511 (line in Coconut source)

@_coconut_tco  #519 (line in Coconut source)
def foldlEntries(  #511 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_X_7], _coconut_typevar_A_0],  #512 (line in Coconut source)
    x: _coconut_typevar_A_0,  #513 (line in Coconut source)
    entries: GenEntries[_coconut_typevar_X_7, _coconut_typevar_E_8]  #514 (line in Coconut source)
    ) -> Either[(_coconut.typing.Tuple[_coconut_typevar_E_8, _coconut_typevar_A_0]), _coconut_typevar_A_0]:  #515 (line in Coconut source)
    """
    foldlEntries :: (a -> GenEntry content tarPath linkTarget -> a) -> a -> GenEntries content tarPath linkTarget e -> Either (e, a) a
    -- from the first entry to the last, with the error if there is one
    """  #519 (line in Coconut source)
    while True:  #511 (line in Coconut source)
        _coconut_case_match_to_6 = entries  #519 (line in Coconut source)
        _coconut_case_match_check_6 = False  # type: _coconut.bool  #521 (line in Coconut source)
        if TYPE_CHECKING:  #521 (line in Coconut source)
            _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #521 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut.unmatched  #521 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #521 (line in Coconut source)
            entry = _coconut.unmatched  #521 (line in Coconut source)
            rest = _coconut.unmatched  #521 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Next):  #521 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_6, Next, 'Next', 2)  # type: _coconut_matched_fields  #521 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #521 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_temp_33[0]  #521 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_33[1]  #521 (line in Coconut source)
                _coconut_case_match_check_6 = True  #521 (line in Coconut source)
        if _coconut_case_match_check_6:  #521 (line in Coconut source)
            entry = _coconut_match_set_name_entry  #521 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #521 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #521 (line in Coconut source)
            try:  #522 (line in Coconut source)
                _coconut_tre_check_0 = foldlEntries is _coconut_recursive_func_2  #522 (line in Coconut source)
            except _coconut.NameError:  #522 (line in Coconut source)
                _coconut_tre_check_0 = False  #522 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #522 (line in Coconut source)
                (func, x, entries,) = (func, func(x, entry), rest(),)  #522 (line in Coconut source)
                continue  #522 (line in Coconut source)
            else:  #522 (line in Coconut source)
                return _coconut_tail_call_of(foldlEntries)(func, func(x, entry), rest())  #522 (line in Coconut source)

        if _coconut_case_match_check_6 is False:  #523 (line in Coconut source)
            if TYPE_CHECKING:  #523 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #523 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Done):  #523 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_6, Done, 'Done', 0)  # type: _coconut_matched_fields  #523 (line in Coconut source)
                if _coconut_match_temp_34 is not None:  #523 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #523 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #523 (line in Coconut source)
                return _coconut_tail_call_of(Right)(x)  #524 (line in Coconut source)
        if _coconut_case_match_check_6 is False:  #525 (line in Coconut source)
            if TYPE_CHECKING:  #525 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #525 (line in Coconut source)
                _coconut_match_set_name_error = _coconut.unmatched  #525 (line in Coconut source)
                error = _coconut.unmatched  #525 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Fail):  #525 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_6, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #525 (line in Coconut source)
                if _coconut_match_temp_35 is not None:  #525 (line in Coconut source)
                    _coconut_match_set_name_error = _coconut_match_temp_35[0]  #525 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #525 (line in Coconut source)
            if _coconut_case_match_check_6:  #525 (line in Coconut source)
                error = _coconut_match_set_name_error  #525 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #525 (line in Coconut source)
                return _coconut_tail_call_of(Left)((error, x))  #526 (line in Coconut source)


        if _coconut_case_match_check_6 is False:  #520 (line in Coconut source)
            if TYPE_CHECKING:  #520 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #520 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Next, 2)[0] or Next) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Done, 0)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Fail, 1)[0] or Fail):  #520 (line in Coconut source)
                    _coconut.match_already_handled()  #520 (line in Coconut source)
                else:  #520 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_6)  #520 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_6)  #520 (line in Coconut source)
                assert not _coconut.isinstance(entries, (_coconut.unhandled_data_type(Next, 2)[0] or Next, _coconut.unhandled_data_type(Done, 0)[0] or Done, _coconut.unhandled_data_type(Fail, 1)[0] or Fail))  #520 (line in Coconut source)
        return None  #511 (line in Coconut source)
_coconut_recursive_func_2 = foldlEntries  #511 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlEntries)  #511 (line in Coconut source)


_coconut_typevar_X_8 = _coconut.typing.TypeVar("_coconut_typevar_X_8", infer_variance=True)  #529 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #529 (line in Coconut source)
_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #529 (line in Coconut source)
_coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #529 (line in Coconut source)

@_coconut_tco  #536 (line in Coconut source)
def mapEntries(  #529 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_X_8], Either[_coconut_typevar_F_1, _coconut_typevar_Y_0]],  #530 (line in Coconut source)
    entries: GenEntries[_coconut_typevar_X_8, _coconut_typevar_E_9]  #531 (line in Coconut source)
    ) -> GenEntries[_coconut_typevar_Y_0, Either[_coconut_typevar_E_9, _coconut_typevar_F_1]]:  #532 (line in Coconut source)
    """
    mapEntries :: (GenEntry content tarPath linkTarget -> Either e' (GenEntry content tarPath linkTarget)) -> GenEntries content tarPath linkTarget e -> GenEntries content tarPath linkTarget (Either e e')
    -- which stops at the first entry that func gives an error for
    """  #536 (line in Coconut source)
    _coconut_case_match_to_7 = entries  #537 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #538 (line in Coconut source)
    if TYPE_CHECKING:  #538 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #538 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Done):  #538 (line in Coconut source)
        _coconut_match_temp_36 = _coconut_match_fields(_coconut_case_match_to_7, Done, 'Done', 0)  # type: _coconut_matched_fields  #538 (line in Coconut source)
        if _coconut_match_temp_36 is not None:  #538 (line in Coconut source)
            _coconut_case_match_check_7 = True  #538 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #538 (line in Coconut source)
        return Done()  #538 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #539 (line in Coconut source)
        if TYPE_CHECKING:  #539 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #539 (line in Coconut source)
            _coconut_match_set_name_error = _coconut.unmatched  #539 (line in Coconut source)
            error = _coconut.unmatched  #539 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Fail):  #539 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_fields(_coconut_case_match_to_7, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #539 (line in Coconut source)
            if _coconut_match_temp_37 is not None:  #539 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_37[0]  #539 (line in Coconut source)
                _coconut_case_match_check_7 = True  #539 (line in Coconut source)
        if _coconut_case_match_check_7:  #539 (line in Coconut source)
            error = _coconut_match_set_name_error  #539 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #539 (line in Coconut source)
            return Fail(Left(error))  #539 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #540 (line in Coconut source)
        if TYPE_CHECKING:  #540 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #540 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut.unmatched  #540 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #540 (line in Coconut source)
            entry = _coconut.unmatched  #540 (line in Coconut source)
            rest = _coconut.unmatched  #540 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Next):  #540 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_match_fields(_coconut_case_match_to_7, Next, 'Next', 2)  # type: _coconut_matched_fields  #540 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #540 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_temp_38[0]  #540 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_38[1]  #540 (line in Coconut source)
                _coconut_case_match_check_7 = True  #540 (line in Coconut source)
        if _coconut_case_match_check_7:  #540 (line in Coconut source)
            entry = _coconut_match_set_name_entry  #540 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #540 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #540 (line in Coconut source)
            return _coconut_tail_call_of(either)(  #540 (line in Coconut source)
                _coconut_forward_compose(Right, Fail), _coconut_complex_partial(_next, {1: lambda: mapEntries(func, rest())}, 2, ()), func(entry))  #541 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #537 (line in Coconut source)
        if TYPE_CHECKING:  #537 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #537 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Done, 0)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Fail, 1)[0] or Fail) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Next, 2)[0] or Next):  #537 (line in Coconut source)
                _coconut.match_already_handled()  #537 (line in Coconut source)
            else:  #537 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #537 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #537 (line in Coconut source)

    raise _coconut_MatchError('match entries:', _coconut_case_match_to_7)  #537 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEntries)  #529 (line in Coconut source)


_coconut_typevar_X_9 = _coconut.typing.TypeVar("_coconut_typevar_X_9", infer_variance=True)  #545 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #545 (line in Coconut source)
_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #545 (line in Coconut source)

@_coconut_tco  #551 (line in Coconut source)
def mapEntriesNoFail(  #545 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_X_9], _coconut_typevar_Y_1],  #546 (line in Coconut source)
    entries: GenEntries[_coconut_typevar_X_9, _coconut_typevar_E_10]  #547 (line in Coconut source)
    ) -> GenEntries[_coconut_typevar_Y_1, _coconut_typevar_E_10]:  #548 (line in Coconut source)
    """
    mapEntriesNoFail :: (GenEntry content tarPath linkTarget -> GenEntry content tarPath linkTarget) -> GenEntries content tarPath linkTarget e -> GenEntries content tarPath linkTarget e
    """  #551 (line in Coconut source)
    _coconut_case_match_to_8 = entries  #552 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #553 (line in Coconut source)
    if TYPE_CHECKING:  #553 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #553 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut.unmatched  #553 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #553 (line in Coconut source)
        entry = _coconut.unmatched  #553 (line in Coconut source)
        rest = _coconut.unmatched  #553 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, Next):  #553 (line in Coconut source)
        _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_8, Next, 'Next', 2)  # type: _coconut_matched_fields  #553 (line in Coconut source)
        if _coconut_match_temp_39 is not None:  #553 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_39[0]  #553 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_39[1]  #553 (line in Coconut source)
            _coconut_case_match_check_8 = True  #553 (line in Coconut source)
    if _coconut_case_match_check_8:  #553 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #553 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #553 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #553 (line in Coconut source)
        return _coconut_tail_call_of(_next)(func(entry), lambda: mapEntriesNoFail(func, rest()))  #553 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #554 (line in Coconut source)
        if TYPE_CHECKING:  #554 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #554 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Done):  #554 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_8, Done, 'Done', 0)  # type: _coconut_matched_fields  #554 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #554 (line in Coconut source)
                _coconut_case_match_check_8 = True  #554 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #554 (line in Coconut source)
            return Done()  #554 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #555 (line in Coconut source)
        if TYPE_CHECKING:  #555 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #555 (line in Coconut source)
            _coconut_match_set_name_error = _coconut.unmatched  #555 (line in Coconut source)
            error = _coconut.unmatched  #555 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Fail):  #555 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_8, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #555 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #555 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_41[0]  #555 (line in Coconut source)
                _coconut_case_match_check_8 = True  #555 (line in Coconut source)
        if _coconut_case_match_check_8:  #555 (line in Coconut source)
            error = _coconut_match_set_name_error  #555 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #555 (line in Coconut source)
            return Fail(error)  #555 (line in Coconut source)


    if _coconut_case_match_check_8 is False:  #552 (line in Coconut source)
        if TYPE_CHECKING:  #552 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #552 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Next, 2)[0] or Next) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Done, 0)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Fail, 1)[0] or Fail):  #552 (line in Coconut source)
                _coconut.match_already_handled()  #552 (line in Coconut source)
            else:  #552 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_8)  #552 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_8)  #552 (line in Coconut source)

    raise _coconut_MatchError('match entries:', _coconut_case_match_to_8)  #552 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEntriesNoFail)  #545 (line in Coconut source)


__all__ = [  #558 (line in Coconut source)
    "FileSize",  #559 (line in Coconut source)
    "Permissions",  #560 (line in Coconut source)
    "EpochTime",  #561 (line in Coconut source)
    "DevMajor",  #562 (line in Coconut source)
    "DevMinor",  #563 (line in Coconut source)
    "TypeCode",  #564 (line in Coconut source)
    "Ownership",  #565 (line in Coconut source)
    "Format",  #566 (line in Coconut source)
    "GenEntryContent",  #567 (line in Coconut source)
    "GenEntry",  #568 (line in Coconut source)
    "fromFilePathToNative",  #569 (line in Coconut source)
    "fromFilePathToWindowsPath",  #570 (line in Coconut source)
    "TarPath",  #571 (line in Coconut source)
    "fromTarPathToPosixPath",  #572 (line in Coconut source)
    "fromTarPath",  #573 (line in Coconut source)
    "fromTarPathToWindowsPath",  #574 (line in Coconut source)
    "ToTarPathResult",  #575 (line in Coconut source)
    "toTarPath_",  #576 (line in Coconut source)
    "toTarPath",  #577 (line in Coconut source)
    "LinkTarget",  #578 (line in Coconut source)
    "toLinkTarget",  #579 (line in Coconut source)
    "fromLinkTargetToPosixPath",  #580 (line in Coconut source)
    "fromLinkTarget",  #581 (line in Coconut source)
    "fromLinkTargetToWindowsPath",  #582 (line in Coconut source)
    "entryPath",  #583 (line in Coconut source)
    "ordinaryFilePermissions",  #584 (line in Coconut source)
    "symbolicLinkPermission",  #585 (line in Coconut source)
    "executableFilePermissions",  #586 (line in Coconut source)
    "directoryPermissions",  #587 (line in Coconut source)
    "simpleEntry",  #588 (line in Coconut source)
    "fileEntry",  #589 (line in Coconut source)
    "symlinkEntry",  #590 (line in Coconut source)
    "directoryEntry",  #591 (line in Coconut source)
    "longLinkEntry",  #592 (line in Coconut source)
    "longSymLinkEntry",  #593 (line in Coconut source)
    "Next",  #594 (line in Coconut source)
    "Done",  #595 (line in Coconut source)
    "Fail",  #596 (line in Coconut source)
    "unfoldEntries",  #597 (line in Coconut source)
    "foldEntries",  #598 (line in Coconut source)
    "foldlEntries",  #599 (line in Coconut source)
    "mapEntries",  #600 (line in Coconut source)
    "mapEntriesNoFail",  #601 (line in Coconut source)
    "EntryContent",  #602 (line in Coconut source)
    "Entry",  #603 (line in Coconut source)
    "GenEntries",  #604 (line in Coconut source)
    "Entries",  #605 (line in Coconut source)
    "V7Format",  #606 (line in Coconut source)
    "UstarFormat",  #607 (line in Coconut source)
    "GnuFormat",  #608 (line in Coconut source)
    "NormalFile",  #609 (line in Coconut source)
    "Directory",  #610 (line in Coconut source)
    "SymbolicLink",  #611 (line in Coconut source)
    "HardLink",  #612 (line in Coconut source)
    "CharacterDevice",  #613 (line in Coconut source)
    "BlockDevice",  #614 (line in Coconut source)
    "NamedPipe",  #615 (line in Coconut source)
    "OtherEntryType",  #616 (line in Coconut source)
    "FileNameEmpty",  #617 (line in Coconut source)
    "FileNameOK",  #618 (line in Coconut source)
    "FileNameTooLong"]  #619 (line in Coconut source)
