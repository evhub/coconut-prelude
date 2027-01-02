#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x37eb7e67

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/VersionInterval.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.VersionInterval: ranges of versions as intervals, in
order, which don't touch each other.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Distribution.Types.Version import Version  #8 (line in Coconut source)
from prelude.Distribution.Types.Version import validVersion  #8 (line in Coconut source)
from prelude.Distribution.Types.Version import version0  #8 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import EarlierVersion  #9 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import IntersectVersionRanges  #9 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import LaterVersion  #9 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import MajorBoundVersion  #9 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import OrEarlierVersion  #9 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import OrLaterVersion  #9 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import ThisVersion  #9 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import UnionVersionRanges  #9 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import VersionRange  #9 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import intersectVersionRanges  #9 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import majorUpperBound  #9 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import noVersion  #9 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import thisVersion  #9 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import unionVersionRanges  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #25 (line in Coconut source)
from prelude.base.deriving import deriving  #25 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)


@deriving(Ord)  #29 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Bound'))  #30 (line in Coconut source)
class _coconut_union_Bound(_coconut.union_base):  #30 (line in Coconut source)
    """
    data Bound = ExclusiveBound | InclusiveBound deriving (Eq, Show)
    """  #33 (line in Coconut source)

    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ExclusiveBound], _coconut.typing.Type[InclusiveBound]], ...]]'  #30 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Bound]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('ExclusiveBound', 'InclusiveBound')  #30 (line in Coconut source)
class ExclusiveBound(_coconut_union_Bound, _coconut.collections.namedtuple("ExclusiveBound", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

class InclusiveBound(_coconut_union_Bound, _coconut.collections.namedtuple("InclusiveBound", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)



if TYPE_CHECKING:  #30 (line in Coconut source)
    Bound: _coconut.typing.TypeAlias = ExclusiveBound | InclusiveBound  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_Bound.__union_variants__ = (ExclusiveBound, InclusiveBound)  #30 (line in Coconut source)
    _coconut_union_Bound.__union__ = _coconut_union_Bound  #30 (line in Coconut source)
    Bound = _coconut_union_Bound  #30 (line in Coconut source)

class LowerBound(_coconut.NamedTuple("LowerBound", [("version", 'Version'), ("bound", 'Bound')])):  #39 (line in Coconut source)
    """
    data LowerBound = LowerBound !Version !Bound deriving (Eq, Show)
    """  #42 (line in Coconut source)


    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('version', 'bound')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        version: Version  #39 (line in Coconut source)
        bound: Bound  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, bound,) = _coconut.data_field_getters(2)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'bound'))  #39 (line in Coconut source)

class _coconut_union_AnyUpperBound(_coconut.union_base):  #45 (line in Coconut source)
    """
    data UpperBound = NoUpperBound | UpperBound !Version !Bound deriving (Eq, Show)
    """  #48 (line in Coconut source)

    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoUpperBound], _coconut.typing.Type[UpperBound]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyUpperBound]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('NoUpperBound', 'UpperBound')  #45 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyUpperBound = _coconut.class_named(_coconut_py_str('AnyUpperBound'))(_coconut_union_AnyUpperBound)  #45 (line in Coconut source)
class NoUpperBound(_coconut_union_AnyUpperBound, _coconut.collections.namedtuple("NoUpperBound", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class UpperBound(_coconut_union_AnyUpperBound, _coconut.NamedTuple("UpperBound", [("version", 'Version'), ("bound", 'Bound')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('version', 'bound')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        version: Version  #51 (line in Coconut source)
        bound: Bound  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, bound,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'bound'))  #51 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    AnyUpperBound: _coconut.typing.TypeAlias = NoUpperBound | UpperBound  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_AnyUpperBound.__union_variants__ = (NoUpperBound, UpperBound)  #45 (line in Coconut source)
    _coconut_union_AnyUpperBound.__union__ = _coconut_union_AnyUpperBound  #45 (line in Coconut source)
    AnyUpperBound = _coconut_union_AnyUpperBound  #45 (line in Coconut source)

class VersionInterval(_coconut.NamedTuple("VersionInterval", [("lower", 'LowerBound'), ("upper", 'AnyUpperBound')])):  #54 (line in Coconut source)
    """
    data VersionInterval = VersionInterval !LowerBound !UpperBound deriving (Eq, Show)
    """  #57 (line in Coconut source)


    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('lower', 'upper')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        lower: LowerBound  #54 (line in Coconut source)
        upper: AnyUpperBound  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lower, upper,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lower', 'upper'))  #54 (line in Coconut source)

class VersionIntervals(_coconut.NamedTuple("VersionIntervals", [("unVersionIntervals", '_coconut.typing.Sequence[VersionInterval]')])):  #60 (line in Coconut source)
    """
    newtype VersionIntervals = VersionIntervals [VersionInterval] deriving (Eq, Show)
    """  #63 (line in Coconut source)


    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('unVersionIntervals',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        unVersionIntervals: _coconut.typing.Sequence[VersionInterval]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unVersionIntervals,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unVersionIntervals',))  #60 (line in Coconut source)

_zero = LowerBound(version0, InclusiveBound())  #66 (line in Coconut source)

#: everything up to a bound: lower bounds are sorted by this, and upper ones
#: by _upper, both of which are the same place for <v and >=v
_lower: _coconut.typing.Callable[[LowerBound], T.Any] = lambda b: (b.version, b.bound == ExclusiveBound())  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    def _upper(upper: AnyUpperBound) -> T.Any:  #73 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #73 (line in Coconut source)
            if _coconut.isinstance(upper, NoUpperBound) or _coconut.isinstance(upper, UpperBound):  #73 (line in Coconut source)
                pass  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(upper)  #73 (line in Coconut source)
        if _coconut.isinstance(upper, NoUpperBound):  #75 (line in Coconut source)
            return (1,)  #75 (line in Coconut source)
        if _coconut.isinstance(upper, UpperBound):  #76 (line in Coconut source)
            v = upper.version  #76 (line in Coconut source)
            bound = upper.bound  #76 (line in Coconut source)
            return (0, v, bound == InclusiveBound())  #76 (line in Coconut source)


        raise _coconut.NotImplementedError  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    @_coconut_match_params('1 upper', {"upper": 'AnyUpperBound', "return": 'T.Any'})  #73 (line in Coconut source)
    def _upper(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, NoUpperBound):  #75 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is NoUpperBound and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, NoUpperBound, 'NoUpperBound', 0)  #75 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)

                return (1,)  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, UpperBound):  #76 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is UpperBound and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, UpperBound, 'UpperBound', 2)  #76 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_3[0]  #76 (line in Coconut source)
                        _coconut_match_set_name_bound = _coconut_match_temp_3[1]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                v = _coconut_match_set_name_v  #76 (line in Coconut source)
                bound = _coconut_match_set_name_bound  #76 (line in Coconut source)

                return (0, v, bound == InclusiveBound())  #76 (line in Coconut source)



        if _coconut_match_check_0 is False:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _upper', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




if TYPE_CHECKING:  #79 (line in Coconut source)
    def doesNotTouch(upper: AnyUpperBound, lower: LowerBound) -> bool:  #79 (line in Coconut source)
        """
    doesNotTouch :: UpperBound -> LowerBound -> Bool
    -- whether there's something between them
    """  #79 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #79 (line in Coconut source)
            if _coconut.isinstance(upper, NoUpperBound):  #79 (line in Coconut source)
                pass  #79 (line in Coconut source)
            elif _coconut.isinstance(upper, UpperBound):  #79 (line in Coconut source)
                _coconut.match_unhandled(upper)  #79 (line in Coconut source)
                if _coconut.isinstance(lower, LowerBound):  #79 (line in Coconut source)
                    pass  #79 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    _coconut.match_must_be_total(lower)  #79 (line in Coconut source)
            else:  #79 (line in Coconut source)
                _coconut.match_must_be_total(upper)  #79 (line in Coconut source)
        if _coconut.isinstance(upper, NoUpperBound):  #87 (line in Coconut source)
            return False  #87 (line in Coconut source)
        if _coconut.isinstance(upper, UpperBound) and _coconut.isinstance(lower, LowerBound):  #88 (line in Coconut source)
            u = upper.version  #89 (line in Coconut source)
            ub = upper.bound  #89 (line in Coconut source)
            l = lower.version  #89 (line in Coconut source)
            lb = lower.bound  #89 (line in Coconut source)
            return (u < l or (u == l and ub == ExclusiveBound() and lb == ExclusiveBound()))  #89 (line in Coconut source)


        raise _coconut.NotImplementedError  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    @_coconut_match_params('2 upper, lower', {"upper": 'AnyUpperBound', "lower": 'LowerBound', "return": 'bool'})  #79 (line in Coconut source)
    def doesNotTouch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
        """
    doesNotTouch :: UpperBound -> LowerBound -> Bool
    -- whether there's something between them
    """  #79 (line in Coconut source)


        _coconut_match_check_1 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        if not _coconut_match_check_1:  #87 (line in Coconut source)
            if _coconut_match_args_len == 2:  #87 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, NoUpperBound):  #87 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is NoUpperBound and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, NoUpperBound, 'NoUpperBound', 0)  #87 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_1 = True  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)

                return False  #87 (line in Coconut source)

        if not _coconut_match_check_1:  #88 (line in Coconut source)
            if _coconut_match_args_len == 2:  #88 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #88 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_6, UpperBound)) and (_coconut.isinstance(_coconut_match_temp_7, LowerBound)):  #88 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is UpperBound and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, UpperBound, 'UpperBound', 2)  #88 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is LowerBound and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, LowerBound, 'LowerBound', 2)  #88 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #88 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_8[0]  #88 (line in Coconut source)
                        _coconut_match_set_name_ub = _coconut_match_temp_8[1]  #88 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_9[0]  #88 (line in Coconut source)
                        _coconut_match_set_name_lb = _coconut_match_temp_9[1]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_1 = True  #88 (line in Coconut source)
            if _coconut_match_check_1:  #88 (line in Coconut source)
                u = _coconut_match_set_name_u  #88 (line in Coconut source)
                ub = _coconut_match_set_name_ub  #88 (line in Coconut source)
                l = _coconut_match_set_name_l  #88 (line in Coconut source)
                lb = _coconut_match_set_name_lb  #88 (line in Coconut source)

                return (u < l or (u == l and ub == ExclusiveBound() and lb == ExclusiveBound()))  #89 (line in Coconut source)



        if _coconut_match_check_1 is False:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def doesNotTouch', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




if TYPE_CHECKING:  #93 (line in Coconut source)
    def _nonempty(interval: VersionInterval) -> bool:  #93 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #93 (line in Coconut source)
            if _coconut.isinstance(interval, VersionInterval):  #93 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = interval[0]  #93 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = interval[1]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, NoUpperBound):  #93 (line in Coconut source)
                    pass  #93 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_1, UpperBound):  #93 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #93 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, LowerBound):  #93 (line in Coconut source)
                        pass  #93 (line in Coconut source)
                    else:  #93 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #93 (line in Coconut source)
                else:  #93 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                _coconut.match_must_be_total(interval)  #93 (line in Coconut source)
        if _coconut.isinstance(interval, VersionInterval) and _coconut.isinstance(interval.upper, NoUpperBound) and _coconut.bool():  #95 (line in Coconut source)
            return True  #95 (line in Coconut source)
        if _coconut.isinstance(interval, VersionInterval) and _coconut.isinstance(interval.lower, LowerBound) and _coconut.isinstance(interval.upper, UpperBound) and _coconut.bool():  #96 (line in Coconut source)
            l = interval.lower.version  #97 (line in Coconut source)
            lb = interval.lower.bound  #97 (line in Coconut source)
            u = interval.upper.version  #97 (line in Coconut source)
            ub = interval.upper.bound  #97 (line in Coconut source)
            return (l < u or (l == u and lb == InclusiveBound() and ub == InclusiveBound()))  #97 (line in Coconut source)


        raise _coconut.NotImplementedError  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_match_params('1 interval', {"interval": 'VersionInterval', "return": 'bool'})  #93 (line in Coconut source)
    def _nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        if not _coconut_match_check_2:  #95 (line in Coconut source)
            if not TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], VersionInterval)) if _coconut_match_args_len == 1 else False  #95 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #95 (line in Coconut source)
                if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #95 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, VersionInterval)):  #95 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is VersionInterval and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, VersionInterval, 'VersionInterval', 2)  #95 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #95 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11[1]  #95 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_12, NoUpperBound):  #95 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is NoUpperBound and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, NoUpperBound, 'NoUpperBound', 0)  #95 (line in Coconut source)
                                if _coconut_match_temp_13 is not None:  #95 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                        _coconut_match_check_2 = True  #95 (line in Coconut source)
                if _coconut_match_check_2:  #95 (line in Coconut source)

                    return True  #95 (line in Coconut source)

        if not _coconut_match_check_2:  #96 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #96 (line in Coconut source)
                if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #96 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, VersionInterval)):  #96 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is VersionInterval and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, VersionInterval, 'VersionInterval', 2)  #96 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #96 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15[0]  #96 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_15[1]  #96 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_16, LowerBound)) and (_coconut.isinstance(_coconut_match_temp_17, UpperBound)):  #96 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is LowerBound and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, LowerBound, 'LowerBound', 2)  #96 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is UpperBound and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, UpperBound, 'UpperBound', 2)  #96 (line in Coconut source)
                                if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_19 is not None):  #96 (line in Coconut source)
                                    _coconut_match_set_name_l = _coconut_match_temp_18[0]  #96 (line in Coconut source)
                                    _coconut_match_set_name_lb = _coconut_match_temp_18[1]  #96 (line in Coconut source)
                                    _coconut_match_set_name_u = _coconut_match_temp_19[0]  #96 (line in Coconut source)
                                    _coconut_match_set_name_ub = _coconut_match_temp_19[1]  #96 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                                        _coconut_match_check_2 = True  #96 (line in Coconut source)
                if _coconut_match_check_2:  #96 (line in Coconut source)
                    l = _coconut_match_set_name_l  #96 (line in Coconut source)
                    lb = _coconut_match_set_name_lb  #96 (line in Coconut source)
                    u = _coconut_match_set_name_u  #96 (line in Coconut source)
                    ub = _coconut_match_set_name_ub  #96 (line in Coconut source)

                    return (l < u or (l == u and lb == InclusiveBound() and ub == InclusiveBound()))  #97 (line in Coconut source)



        if _coconut_match_check_2 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nonempty', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




def _joined(acc: _coconut.typing.Sequence[VersionInterval], new: VersionInterval) -> _coconut.typing.Sequence[VersionInterval]:  #101 (line in Coconut source)
    return ([*acc, new]  #102 (line in Coconut source)
        if not acc or doesNotTouch(acc[-1].upper, new.lower)  #103 (line in Coconut source)
        else [  #104 (line in Coconut source)
            *acc[:-1],  #105 (line in Coconut source)
            VersionInterval(acc[-1].lower, max(acc[-1].upper, new.upper, key=_upper))])  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #101 (line in Coconut source)


def _in_order(intervals: _coconut.typing.Sequence[VersionInterval]) -> _coconut.typing.Sequence[VersionInterval]:  #111 (line in Coconut source)
    return reduce(_joined, sorted(intervals, key=_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.lower) if TYPE_CHECKING else _coconut.operator.attrgetter("lower")), (_lower, 0, False))), ())  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #111 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    def _intervals(vr: VersionRange) -> _coconut.typing.Sequence[VersionInterval]:  #115 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #115 (line in Coconut source)
            if _coconut.isinstance(vr, _coconut.unhandled_data_type(ThisVersion, 1)[0] or ThisVersion) or _coconut.isinstance(vr, _coconut.unhandled_data_type(LaterVersion, 1)[0] or LaterVersion) or _coconut.isinstance(vr, _coconut.unhandled_data_type(OrLaterVersion, 1)[0] or OrLaterVersion) or _coconut.isinstance(vr, _coconut.unhandled_data_type(EarlierVersion, 1)[0] or EarlierVersion) or _coconut.isinstance(vr, _coconut.unhandled_data_type(OrEarlierVersion, 1)[0] or OrEarlierVersion) or _coconut.isinstance(vr, _coconut.unhandled_data_type(MajorBoundVersion, 1)[0] or MajorBoundVersion) or _coconut.isinstance(vr, _coconut.unhandled_data_type(UnionVersionRanges, 2)[0] or UnionVersionRanges) or _coconut.isinstance(vr, _coconut.unhandled_data_type(IntersectVersionRanges, 2)[0] or IntersectVersionRanges):  #115 (line in Coconut source)
                pass  #115 (line in Coconut source)
            else:  #115 (line in Coconut source)
                _coconut.match_must_be_total(vr)  #115 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ThisVersion, 'ThisVersion', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, LaterVersion, 'LaterVersion', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, OrLaterVersion, 'OrLaterVersion', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, EarlierVersion, 'EarlierVersion', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, EarlierVersion, 'EarlierVersion', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, OrEarlierVersion, 'OrEarlierVersion', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, MajorBoundVersion, 'MajorBoundVersion', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, UnionVersionRanges, 'UnionVersionRanges', 2)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, IntersectVersionRanges, 'IntersectVersionRanges', 2)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        if _coconut.isinstance(vr, ThisVersion):  #117 (line in Coconut source)
            _coconut_case_v_0 = _coconut.data_fields_tuple(_coconut.fields_of(ThisVersion)(vr))[0]  #117 (line in Coconut source)
            return [VersionInterval(LowerBound(_coconut_case_v_0, InclusiveBound()), UpperBound(_coconut_case_v_0, InclusiveBound())),]  #118 (line in Coconut source)
        if _coconut.isinstance(vr, LaterVersion):  #120 (line in Coconut source)
            _coconut_case_v_1 = _coconut.data_fields_tuple(_coconut.fields_of(LaterVersion)(vr))[0]  #120 (line in Coconut source)
            return [VersionInterval(LowerBound(_coconut_case_v_1, ExclusiveBound()), NoUpperBound()),]  #121 (line in Coconut source)
        if _coconut.isinstance(vr, OrLaterVersion):  #123 (line in Coconut source)
            _coconut_case_v_2 = _coconut.data_fields_tuple(_coconut.fields_of(OrLaterVersion)(vr))[0]  #123 (line in Coconut source)
            return [VersionInterval(LowerBound(_coconut_case_v_2, InclusiveBound()), NoUpperBound()),]  #124 (line in Coconut source)
        if _coconut.isinstance(vr, EarlierVersion):  #126 (line in Coconut source)
            _coconut_case_v_3 = _coconut.data_fields_tuple(_coconut.fields_of(EarlierVersion)(vr))[0]  #126 (line in Coconut source)
            if _coconut_case_v_3 == version0:  #126 (line in Coconut source)
                return []  #126 (line in Coconut source)
        if _coconut.isinstance(vr, EarlierVersion):  #127 (line in Coconut source)
            _coconut_case_v_4 = _coconut.data_fields_tuple(_coconut.fields_of(EarlierVersion)(vr))[0]  #127 (line in Coconut source)
            return [VersionInterval(_zero, UpperBound(_coconut_case_v_4, ExclusiveBound())),]  #127 (line in Coconut source)
        if _coconut.isinstance(vr, OrEarlierVersion):  #128 (line in Coconut source)
            _coconut_case_v_5 = _coconut.data_fields_tuple(_coconut.fields_of(OrEarlierVersion)(vr))[0]  #128 (line in Coconut source)
            return [VersionInterval(_zero, UpperBound(_coconut_case_v_5, InclusiveBound())),]  #128 (line in Coconut source)
        if _coconut.isinstance(vr, MajorBoundVersion):  #129 (line in Coconut source)
            _coconut_case_v_6 = _coconut.data_fields_tuple(_coconut.fields_of(MajorBoundVersion)(vr))[0]  #129 (line in Coconut source)
            return [VersionInterval(  #130 (line in Coconut source)
                    LowerBound(_coconut_case_v_6, InclusiveBound()),  #131 (line in Coconut source)
                    UpperBound(majorUpperBound(_coconut_case_v_6), ExclusiveBound())),]  #132 (line in Coconut source)
        if _coconut.isinstance(vr, UnionVersionRanges):  #135 (line in Coconut source)
            _coconut_case_a_0 = _coconut.data_fields_tuple(_coconut.fields_of(UnionVersionRanges)(vr))[0]  #135 (line in Coconut source)
            _coconut_case_b_0 = _coconut.data_fields_tuple(_coconut.fields_of(UnionVersionRanges)(vr))[1]  #135 (line in Coconut source)
            return [*_intervals(_coconut_case_a_0), *_intervals(_coconut_case_b_0)]  #135 (line in Coconut source)
        if _coconut.isinstance(vr, IntersectVersionRanges):  #136 (line in Coconut source)
            _coconut_case_a_1 = _coconut.data_fields_tuple(_coconut.fields_of(IntersectVersionRanges)(vr))[0]  #136 (line in Coconut source)
            _coconut_case_b_1 = _coconut.data_fields_tuple(_coconut.fields_of(IntersectVersionRanges)(vr))[1]  #136 (line in Coconut source)
            return [both  #137 (line in Coconut source)
                for x in _in_order(_intervals(_coconut_case_a_1))  #138 (line in Coconut source)
                for y in _in_order(_intervals(_coconut_case_b_1))  #139 (line in Coconut source)
                for both in [  #140 (line in Coconut source)
                    VersionInterval(  #141 (line in Coconut source)
                        max(x.lower, y.lower, key=_lower), min(x.upper, y.upper, key=_upper)),]  #142 (line in Coconut source)
                if _nonempty(both)]  #145 (line in Coconut source)


        raise _coconut.NotImplementedError  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    @_coconut_match_params('1 vr', {"vr": 'VersionRange', "return": '_coconut.typing.Sequence[VersionInterval]'})  #115 (line in Coconut source)
    def _intervals(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        if not TYPE_CHECKING:  #115 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_sentinel  #115 (line in Coconut source)
        if not _coconut_match_check_3:  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, ThisVersion if TYPE_CHECKING or _coconut_type(ThisVersion) is _coconut_type else _coconut_checkable(ThisVersion)):  #117 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, ThisVersion, 'ThisVersion', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_22[0]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_3 = True  #117 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #117 (line in Coconut source)
                        _coconut_match_check_3 = None  #117 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_21, ThisVersion, 'ThisVersion', 1, ())  #117 (line in Coconut source)
            if _coconut_match_check_3:  #117 (line in Coconut source)
                v = _coconut_match_set_name_v  #117 (line in Coconut source)

                return [VersionInterval(LowerBound(v, InclusiveBound()), UpperBound(v, InclusiveBound())),]  #118 (line in Coconut source)

        if not _coconut_match_check_3:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, LaterVersion if TYPE_CHECKING or _coconut_type(LaterVersion) is _coconut_type else _coconut_checkable(LaterVersion)):  #120 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, LaterVersion, 'LaterVersion', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_24[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_3 = True  #120 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #120 (line in Coconut source)
                        _coconut_match_check_3 = None  #120 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_23, LaterVersion, 'LaterVersion', 1, ())  #120 (line in Coconut source)
            if _coconut_match_check_3:  #120 (line in Coconut source)
                v = _coconut_match_set_name_v  #120 (line in Coconut source)

                return [VersionInterval(LowerBound(v, ExclusiveBound()), NoUpperBound()),]  #121 (line in Coconut source)

        if not _coconut_match_check_3:  #123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, OrLaterVersion if TYPE_CHECKING or _coconut_type(OrLaterVersion) is _coconut_type else _coconut_checkable(OrLaterVersion)):  #123 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, OrLaterVersion, 'OrLaterVersion', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_26[0]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_3 = True  #123 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #123 (line in Coconut source)
                        _coconut_match_check_3 = None  #123 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_25, OrLaterVersion, 'OrLaterVersion', 1, ())  #123 (line in Coconut source)
            if _coconut_match_check_3:  #123 (line in Coconut source)
                v = _coconut_match_set_name_v  #123 (line in Coconut source)

                return [VersionInterval(LowerBound(v, InclusiveBound()), NoUpperBound()),]  #124 (line in Coconut source)

        if not _coconut_match_check_3:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, EarlierVersion if TYPE_CHECKING or _coconut_type(EarlierVersion) is _coconut_type else _coconut_checkable(EarlierVersion)):  #126 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_27, EarlierVersion, 'EarlierVersion', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_20[0]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_3 = True  #126 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #126 (line in Coconut source)
                        _coconut_match_check_3 = None  #126 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_27, EarlierVersion, 'EarlierVersion', 1, ())  #126 (line in Coconut source)
            if _coconut_match_check_3:  #126 (line in Coconut source)
                v = _coconut_match_set_name_v  #126 (line in Coconut source)
                if v == version0:  #126 (line in Coconut source)

                    return []  #126 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_3 = False  #126 (line in Coconut source)

        if not _coconut_match_check_3:  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #127 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_20 is _coconut_match_temp_28 or _coconut.isinstance(_coconut_match_temp_28, EarlierVersion if TYPE_CHECKING or _coconut_type(EarlierVersion) is _coconut_type else _coconut_checkable(EarlierVersion))):  #127 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, EarlierVersion, 'EarlierVersion', 1) if TYPE_CHECKING or _coconut_match_temp_20 is not _coconut_match_temp_28 else _coconut_match_temp_28  # type: _coconut_matched_fields  #127 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_29[0]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_3 = True  #127 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #127 (line in Coconut source)
                        _coconut_match_check_3 = None  #127 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_28, EarlierVersion, 'EarlierVersion', 1, ())  #127 (line in Coconut source)
            if _coconut_match_check_3:  #127 (line in Coconut source)
                v = _coconut_match_set_name_v  #127 (line in Coconut source)

                return [VersionInterval(_zero, UpperBound(v, ExclusiveBound())),]  #127 (line in Coconut source)

        if not _coconut_match_check_3:  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, OrEarlierVersion if TYPE_CHECKING or _coconut_type(OrEarlierVersion) is _coconut_type else _coconut_checkable(OrEarlierVersion)):  #128 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, OrEarlierVersion, 'OrEarlierVersion', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_31[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_3 = True  #128 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #128 (line in Coconut source)
                        _coconut_match_check_3 = None  #128 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_30, OrEarlierVersion, 'OrEarlierVersion', 1, ())  #128 (line in Coconut source)
            if _coconut_match_check_3:  #128 (line in Coconut source)
                v = _coconut_match_set_name_v  #128 (line in Coconut source)

                return [VersionInterval(_zero, UpperBound(v, InclusiveBound())),]  #128 (line in Coconut source)

        if not _coconut_match_check_3:  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, MajorBoundVersion if TYPE_CHECKING or _coconut_type(MajorBoundVersion) is _coconut_type else _coconut_checkable(MajorBoundVersion)):  #129 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, MajorBoundVersion, 'MajorBoundVersion', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_33[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_3 = True  #129 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #129 (line in Coconut source)
                        _coconut_match_check_3 = None  #129 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_32, MajorBoundVersion, 'MajorBoundVersion', 1, ())  #129 (line in Coconut source)
            if _coconut_match_check_3:  #129 (line in Coconut source)
                v = _coconut_match_set_name_v  #129 (line in Coconut source)

                return [VersionInterval(  #130 (line in Coconut source)
                        LowerBound(v, InclusiveBound()),  #131 (line in Coconut source)
                        UpperBound(majorUpperBound(v), ExclusiveBound())),]  #132 (line in Coconut source)

        if not _coconut_match_check_3:  #135 (line in Coconut source)
            if _coconut_match_args_len == 1:  #135 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, UnionVersionRanges if TYPE_CHECKING or _coconut_type(UnionVersionRanges) is _coconut_type else _coconut_checkable(UnionVersionRanges)):  #135 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, UnionVersionRanges, 'UnionVersionRanges', 2)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #135 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_35[0]  #135 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_35[1]  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_3 = True  #135 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #135 (line in Coconut source)
                        _coconut_match_check_3 = None  #135 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_34, UnionVersionRanges, 'UnionVersionRanges', 2, ())  #135 (line in Coconut source)
            if _coconut_match_check_3:  #135 (line in Coconut source)
                a = _coconut_match_set_name_a  #135 (line in Coconut source)
                b = _coconut_match_set_name_b  #135 (line in Coconut source)

                return [*_intervals(a), *_intervals(b)]  #135 (line in Coconut source)

        if not _coconut_match_check_3:  #136 (line in Coconut source)
            if _coconut_match_args_len == 1:  #136 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, IntersectVersionRanges if TYPE_CHECKING or _coconut_type(IntersectVersionRanges) is _coconut_type else _coconut_checkable(IntersectVersionRanges)):  #136 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, IntersectVersionRanges, 'IntersectVersionRanges', 2)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #136 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_37[0]  #136 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_37[1]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_3 = True  #136 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #136 (line in Coconut source)
                        _coconut_match_check_3 = None  #136 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_36, IntersectVersionRanges, 'IntersectVersionRanges', 2, ())  #136 (line in Coconut source)
            if _coconut_match_check_3:  #136 (line in Coconut source)
                a = _coconut_match_set_name_a  #136 (line in Coconut source)
                b = _coconut_match_set_name_b  #136 (line in Coconut source)

                return [both  #137 (line in Coconut source)
                    for x in _in_order(_intervals(a))  #138 (line in Coconut source)
                    for y in _in_order(_intervals(b))  #139 (line in Coconut source)
                    for both in [  #140 (line in Coconut source)
                        VersionInterval(  #141 (line in Coconut source)
                            max(x.lower, y.lower, key=_lower), min(x.upper, y.upper, key=_upper)),]  #142 (line in Coconut source)
                    if _nonempty(both)]  #145 (line in Coconut source)



        if not _coconut_match_check_3:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _intervals', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #115 (line in Coconut source)




def toVersionIntervals(vr: VersionRange) -> VersionIntervals:  #149 (line in Coconut source)
    """
    toVersionIntervals :: VersionRange -> VersionIntervals
    """  #152 (line in Coconut source)
    return VersionIntervals(list(_in_order(_intervals(vr))))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toVersionIntervals)  #149 (line in Coconut source)


def asVersionIntervals(vr: VersionRange) -> _coconut.typing.Sequence[VersionInterval]:  #156 (line in Coconut source)
    """
    asVersionIntervals :: VersionRange -> [VersionInterval]
    """  #159 (line in Coconut source)
    return toVersionIntervals(vr).unVersionIntervals  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asVersionIntervals)  #156 (line in Coconut source)


def invariantVersionIntervals(intervals: VersionIntervals) -> bool:  #163 (line in Coconut source)
    """
    invariantVersionIntervals :: VersionIntervals -> Bool
    -- whether they're in order, and none is empty or touches the next
    """  #167 (line in Coconut source)
    _coconut_where_xs_0 = intervals.unVersionIntervals  #174 (line in Coconut source)


    return all(  #168 (line in Coconut source)
        (validVersion(i.lower.version)  #169 (line in Coconut source)
        and (i.upper == NoUpperBound() or validVersion(T.cast(T.Any, i.upper).version))  #170 (line in Coconut source)
        and _nonempty(i)  #171 (line in Coconut source)
        for i in _coconut_where_xs_0)  #172 (line in Coconut source)
        ) and all((doesNotTouch(i.upper, j.lower) for i, j in zip(_coconut_where_xs_0, _coconut_where_xs_0[1:])))  #173 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(invariantVersionIntervals)  #163 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def mkVersionIntervals(xs: _coconut.typing.Sequence[VersionInterval]) -> Maybe[VersionIntervals]:  #177 (line in Coconut source)
    """
    mkVersionIntervals :: [VersionInterval] -> Maybe VersionIntervals
    """  #180 (line in Coconut source)
    _coconut_where_intervals_0 = VersionIntervals(xs)  #182 (line in Coconut source)


    if invariantVersionIntervals(_coconut_where_intervals_0):  #181 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_intervals_0)  #181 (line in Coconut source)
    return nothing  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkVersionIntervals)  #177 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def _range(interval: VersionInterval) -> VersionRange:  #185 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #185 (line in Coconut source)
            if _coconut.isinstance(interval, VersionInterval):  #185 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = interval[1]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, NoUpperBound) or _coconut.isinstance(_coconut_exhaustiveness_field_2, UpperBound):  #185 (line in Coconut source)
                    pass  #185 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #185 (line in Coconut source)
            else:  #185 (line in Coconut source)
                _coconut.match_must_be_total(interval)  #185 (line in Coconut source)
        if _coconut.isinstance(interval, VersionInterval) and _coconut.isinstance(interval.upper, NoUpperBound) and _coconut.bool():  #187 (line in Coconut source)
            _coconut_case_lower_0 = interval.lower  #187 (line in Coconut source)
            return _from(_coconut_case_lower_0)  #187 (line in Coconut source)
        if _coconut.isinstance(interval, VersionInterval) and _coconut.isinstance(interval.lower, LowerBound) and _coconut.isinstance(interval.upper, UpperBound) and _coconut.bool():  #188 (line in Coconut source)
            v = interval.lower.version  #189 (line in Coconut source)
            lb = interval.lower.bound  #189 (line in Coconut source)
            _coconut_case_u_0 = interval.upper.version  #189 (line in Coconut source)
            _coconut_case_ub_0 = interval.upper.bound  #189 (line in Coconut source)
            if (v == _coconut_case_u_0 and lb == InclusiveBound() and _coconut_case_ub_0 == InclusiveBound()):  #189 (line in Coconut source)
                return thisVersion(v)  #190 (line in Coconut source)
        if _coconut.isinstance(interval, VersionInterval) and _coconut.isinstance(interval.upper, UpperBound) and _coconut.bool():  #191 (line in Coconut source)
            _coconut_case_lower_1 = interval.lower  #192 (line in Coconut source)
            _coconut_case_u_1 = interval.upper.version  #192 (line in Coconut source)
            _coconut_case_ub_1 = interval.upper.bound  #192 (line in Coconut source)
            _coconut_where_upto_0 = OrEarlierVersion(_coconut_case_u_1) if _coconut_case_ub_1 == InclusiveBound() else EarlierVersion(_coconut_case_u_1)  #194 (line in Coconut source)


            return (_coconut_where_upto_0 if _coconut_case_lower_1 == _zero else intersectVersionRanges(_from(_coconut_case_lower_1), _coconut_where_upto_0))  #192 (line in Coconut source)

        raise _coconut.NotImplementedError  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('1 interval', {"interval": 'VersionInterval', "return": 'VersionRange'})  #185 (line in Coconut source)
    def _range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        if not _coconut_match_check_4:  #187 (line in Coconut source)
            if not TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], VersionInterval)) if _coconut_match_args_len == 1 else False  #187 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #187 (line in Coconut source)
                if _coconut_match_args_len == 1:  #187 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #187 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_38, VersionInterval)):  #187 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is VersionInterval and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, VersionInterval, 'VersionInterval', 2)  #187 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #187 (line in Coconut source)
                            _coconut_match_set_name_lower = _coconut_match_temp_39[0]  #187 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_temp_39[1]  #187 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_40, NoUpperBound):  #187 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is NoUpperBound and _coconut.len(_coconut_match_temp_40) == 0 else _coconut_match_data_fields(_coconut_match_temp_40, NoUpperBound, 'NoUpperBound', 0)  #187 (line in Coconut source)
                                if _coconut_match_temp_41 is not None:  #187 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                                        _coconut_match_check_4 = True  #187 (line in Coconut source)
                if _coconut_match_check_4:  #187 (line in Coconut source)
                    lower = _coconut_match_set_name_lower  #187 (line in Coconut source)

                    return _coconut_tail_call_of(_from)(lower)  #187 (line in Coconut source)

        if not _coconut_match_check_4:  #188 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #188 (line in Coconut source)
                if _coconut_match_args_len == 1:  #188 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #188 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_42, VersionInterval)):  #188 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is VersionInterval and _coconut.len(_coconut_match_temp_42) == 2 else _coconut_match_data_fields(_coconut_match_temp_42, VersionInterval, 'VersionInterval', 2)  #188 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #188 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_43[0]  #188 (line in Coconut source)
                            _coconut_match_temp_45 = _coconut_match_temp_43[1]  #188 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_44, LowerBound)) and (_coconut.isinstance(_coconut_match_temp_45, UpperBound)):  #188 (line in Coconut source)
                                _coconut_match_temp_46 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is LowerBound and _coconut.len(_coconut_match_temp_44) == 2 else _coconut_match_data_fields(_coconut_match_temp_44, LowerBound, 'LowerBound', 2)  #188 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is UpperBound and _coconut.len(_coconut_match_temp_45) == 2 else _coconut_match_data_fields(_coconut_match_temp_45, UpperBound, 'UpperBound', 2)  #188 (line in Coconut source)
                                if (_coconut_match_temp_46 is not None) and (_coconut_match_temp_47 is not None):  #188 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_46[0]  #188 (line in Coconut source)
                                    _coconut_match_set_name_lb = _coconut_match_temp_46[1]  #188 (line in Coconut source)
                                    _coconut_match_set_name_u = _coconut_match_temp_47[0]  #188 (line in Coconut source)
                                    _coconut_match_set_name_ub = _coconut_match_temp_47[1]  #188 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #188 (line in Coconut source)
                                        _coconut_match_check_4 = True  #188 (line in Coconut source)
                if _coconut_match_check_4:  #188 (line in Coconut source)
                    v = _coconut_match_set_name_v  #188 (line in Coconut source)
                    lb = _coconut_match_set_name_lb  #188 (line in Coconut source)
                    u = _coconut_match_set_name_u  #188 (line in Coconut source)
                    ub = _coconut_match_set_name_ub  #188 (line in Coconut source)
                    if (v == u and lb == InclusiveBound() and ub == InclusiveBound()):  #189 (line in Coconut source)

                        return _coconut_tail_call_of(thisVersion)(v)  #190 (line in Coconut source)
                    else:  #188 (line in Coconut source)
                        _coconut_match_check_4 = False  #188 (line in Coconut source)
                        if not TYPE_CHECKING:  #188 (line in Coconut source)
                            _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], VersionInterval)) if _coconut_match_args_len == 1 else False  #188 (line in Coconut source)

        if not _coconut_match_check_4:  #191 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #191 (line in Coconut source)
                if _coconut_match_args_len == 1:  #191 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0]  #191 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_48, VersionInterval)):  #191 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is VersionInterval and _coconut.len(_coconut_match_temp_48) == 2 else _coconut_match_data_fields(_coconut_match_temp_48, VersionInterval, 'VersionInterval', 2)  #191 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #191 (line in Coconut source)
                            _coconut_match_set_name_lower = _coconut_match_temp_49[0]  #191 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_temp_49[1]  #191 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_50, UpperBound):  #191 (line in Coconut source)
                                _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is UpperBound and _coconut.len(_coconut_match_temp_50) == 2 else _coconut_match_data_fields(_coconut_match_temp_50, UpperBound, 'UpperBound', 2)  #191 (line in Coconut source)
                                if _coconut_match_temp_51 is not None:  #191 (line in Coconut source)
                                    _coconut_match_set_name_u = _coconut_match_temp_51[0]  #191 (line in Coconut source)
                                    _coconut_match_set_name_ub = _coconut_match_temp_51[1]  #191 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #191 (line in Coconut source)
                                        _coconut_match_check_4 = True  #191 (line in Coconut source)
                if _coconut_match_check_4:  #191 (line in Coconut source)
                    lower = _coconut_match_set_name_lower  #191 (line in Coconut source)
                    u = _coconut_match_set_name_u  #191 (line in Coconut source)
                    ub = _coconut_match_set_name_ub  #191 (line in Coconut source)

                    _coconut_where_upto_0 = OrEarlierVersion(u) if ub == InclusiveBound() else EarlierVersion(u)  #194 (line in Coconut source)


                    if lower == _zero:  #192 (line in Coconut source)
                        return _coconut_where_upto_0  #192 (line in Coconut source)
                    return _coconut_tail_call_of(intersectVersionRanges)(_from(lower), _coconut_where_upto_0)  #192 (line in Coconut source)


        if _coconut_match_check_4 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _range', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




@_coconut_tco  #197 (line in Coconut source)
def _from(lower: LowerBound) -> VersionRange:  #197 (line in Coconut source)
    return _coconut_tail_call_of((OrLaterVersion if lower.bound == InclusiveBound() else LaterVersion))(lower.version)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from)  #197 (line in Coconut source)


def fromVersionIntervals(intervals: VersionIntervals) -> VersionRange:  #201 (line in Coconut source)
    """
    fromVersionIntervals :: VersionIntervals -> VersionRange
    """  #204 (line in Coconut source)
    _coconut_where_ranges_0 = [_range(i) for i in reversed(intervals.unVersionIntervals)]  #210 (line in Coconut source)


    return (  #205 (line in Coconut source)
        reduce(lambda acc, vr: unionVersionRanges(vr, acc), _coconut_where_ranges_0) if  #206 (line in Coconut source)
        _coconut_where_ranges_0 else noVersion)  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromVersionIntervals)  #201 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def normaliseVersionRange2(vr: VersionRange) -> VersionRange:  #213 (line in Coconut source)
    """
    normaliseVersionRange2 :: VersionRange -> VersionRange
    -- the same versions, by way of their intervals
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(fromVersionIntervals)(toVersionIntervals(vr))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normaliseVersionRange2)  #213 (line in Coconut source)


def relaxLastInterval(intervals: VersionIntervals) -> VersionIntervals:  #221 (line in Coconut source)
    """
    relaxLastInterval :: VersionIntervals -> VersionIntervals
    -- without the last upper bound
    """  #225 (line in Coconut source)
    _coconut_where_xs_1 = intervals.unVersionIntervals  #229 (line in Coconut source)


    return VersionIntervals(  #226 (line in Coconut source)
        [*_coconut_where_xs_1[:-1], *(i._replace(upper=NoUpperBound()) for i in _coconut_where_xs_1[-1:])])  #227 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(relaxLastInterval)  #221 (line in Coconut source)


def relaxHeadInterval(intervals: VersionIntervals) -> VersionIntervals:  #232 (line in Coconut source)
    """
    relaxHeadInterval :: VersionIntervals -> VersionIntervals
    -- without the first lower bound
    """  #236 (line in Coconut source)
    _coconut_where_xs_2 = intervals.unVersionIntervals  #238 (line in Coconut source)


    return VersionIntervals([*(i._replace(lower=_zero) for i in _coconut_where_xs_2[:1]), *_coconut_where_xs_2[1:]])  #237 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(relaxHeadInterval)  #232 (line in Coconut source)


__all__ = [  #241 (line in Coconut source)
    "AnyUpperBound",  #242 (line in Coconut source)
    "asVersionIntervals",  #243 (line in Coconut source)
    "Bound",  #244 (line in Coconut source)
    "doesNotTouch",  #245 (line in Coconut source)
    "ExclusiveBound",  #246 (line in Coconut source)
    "fromVersionIntervals",  #247 (line in Coconut source)
    "InclusiveBound",  #248 (line in Coconut source)
    "invariantVersionIntervals",  #249 (line in Coconut source)
    "LowerBound",  #250 (line in Coconut source)
    "mkVersionIntervals",  #251 (line in Coconut source)
    "normaliseVersionRange2",  #252 (line in Coconut source)
    "NoUpperBound",  #253 (line in Coconut source)
    "relaxHeadInterval",  #254 (line in Coconut source)
    "relaxLastInterval",  #255 (line in Coconut source)
    "toVersionIntervals",  #256 (line in Coconut source)
    "UpperBound",  #257 (line in Coconut source)
    "VersionInterval",  #258 (line in Coconut source)
    "VersionIntervals"]  #259 (line in Coconut source)
