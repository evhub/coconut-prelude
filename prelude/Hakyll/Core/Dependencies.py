#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x781de617

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Hakyll/Core/Dependencies.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Dependencies (the hakyll package): what items were made from, and
so which of them are out of date.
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

from prelude.base.show import show  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.Data.Set import Set  #10 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #11 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import filterMatches  #12 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import Pattern  #12 (line in Coconut source)


class _coconut_union_DependencySelector(_coconut.union_base):  #15 (line in Coconut source)
    """
    data DependencySelector = PatternDependency Pattern (Set Identifier) | IdentifierDependency Identifier
    -- a pattern, with what matched it
    """  #19 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PatternDependency], _coconut.typing.Type[IdentifierDependency]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DependencySelector]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('PatternDependency', 'IdentifierDependency')  #15 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DependencySelector = _coconut.class_named(_coconut_py_str('DependencySelector'))(_coconut_union_DependencySelector)  #15 (line in Coconut source)
class PatternDependency(_coconut_union_DependencySelector, _coconut.NamedTuple("PatternDependency", [("pattern", 'Pattern'), ("matching", 'Set[Identifier]')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('pattern', 'matching')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        pattern: Pattern  #20 (line in Coconut source)
        matching: Set[Identifier]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern, matching,) = _coconut.data_field_getters(2)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern', 'matching'))  #20 (line in Coconut source)
class IdentifierDependency(_coconut_union_DependencySelector, _coconut.NamedTuple("IdentifierDependency", [("identifier", 'Identifier')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('identifier',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        identifier: Identifier  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (identifier,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('identifier',))  #21 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    DependencySelector: _coconut.typing.TypeAlias = PatternDependency | IdentifierDependency  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_DependencySelector.__union_variants__ = (PatternDependency, IdentifierDependency)  #15 (line in Coconut source)
    _coconut_union_DependencySelector.__union__ = _coconut_union_DependencySelector  #15 (line in Coconut source)
    DependencySelector = _coconut_union_DependencySelector  #15 (line in Coconut source)

class _coconut_union_DependencyKind(_coconut.union_base):  #24 (line in Coconut source)
    """
    data DependencyKind = KindContent | KindMetadata
    """  #27 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[KindContent], _coconut.typing.Type[KindMetadata]], ...]]'  #24 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DependencyKind]]'  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_union_variants = ('KindContent', 'KindMetadata')  #24 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DependencyKind = _coconut.class_named(_coconut_py_str('DependencyKind'))(_coconut_union_DependencyKind)  #24 (line in Coconut source)
class KindContent(_coconut_union_DependencyKind, _coconut.collections.namedtuple("KindContent", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

class KindMetadata(_coconut_union_DependencyKind, _coconut.collections.namedtuple("KindMetadata", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)



if TYPE_CHECKING:  #24 (line in Coconut source)
    DependencyKind: _coconut.typing.TypeAlias = KindContent | KindMetadata  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_union_DependencyKind.__union_variants__ = (KindContent, KindMetadata)  #24 (line in Coconut source)
    _coconut_union_DependencyKind.__union__ = _coconut_union_DependencyKind  #24 (line in Coconut source)
    DependencyKind = _coconut_union_DependencyKind  #24 (line in Coconut source)

class _coconut_union_Dependency(_coconut.union_base):  #32 (line in Coconut source)
    """
    data Dependency = Dependency DependencyKind DependencySelector | AlwaysOutOfDate
    -- DependsOn is Haskell's constructor with the name of the type
    """  #36 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DependsOn], _coconut.typing.Type[AlwaysOutOfDate]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Dependency]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('DependsOn', 'AlwaysOutOfDate')  #32 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Dependency = _coconut.class_named(_coconut_py_str('Dependency'))(_coconut_union_Dependency)  #32 (line in Coconut source)
class DependsOn(_coconut_union_Dependency, _coconut.NamedTuple("DependsOn", [("kind", 'DependencyKind'), ("selector", 'DependencySelector')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('kind', 'selector')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        kind: DependencyKind  #37 (line in Coconut source)
        selector: DependencySelector  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, selector,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'selector'))  #37 (line in Coconut source)
class AlwaysOutOfDate(_coconut_union_Dependency, _coconut.collections.namedtuple("AlwaysOutOfDate", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)



#: type DependencyFacts = Map Identifier [Dependency]
if TYPE_CHECKING:  #32 (line in Coconut source)
    Dependency: _coconut.typing.TypeAlias = DependsOn | AlwaysOutOfDate  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_Dependency.__union_variants__ = (DependsOn, AlwaysOutOfDate)  #32 (line in Coconut source)
    _coconut_union_Dependency.__union__ = _coconut_union_Dependency  #32 (line in Coconut source)
    Dependency = _coconut_union_Dependency  #32 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    DependencyFacts = _coconut.TypeAliasType("DependencyFacts", 'T.Mapping[Identifier, T.Tuple[Dependency, ...]]')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    DependencyFacts = _coconut_type_alias('DependencyFacts', 'T.Mapping[Identifier, T.Tuple[Dependency, ...]]', _coconut.globals())  #42 (line in Coconut source)



def contentDependency(selector: DependencySelector) -> Dependency:  #45 (line in Coconut source)
    """
    contentDependency :: DependencySelector -> Dependency
    """  #48 (line in Coconut source)
    return DependsOn(KindContent(), selector)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contentDependency)  #45 (line in Coconut source)


def metadataDependency(selector: DependencySelector) -> Dependency:  #52 (line in Coconut source)
    """
    metadataDependency :: DependencySelector -> Dependency
    -- on nothing but its metadata
    """  #56 (line in Coconut source)
    return DependsOn(KindMetadata(), selector)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metadataDependency)  #52 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    def described(dependency: Dependency) -> str:  #60 (line in Coconut source)
        """A dependency in a few words, however many things it's on."""  #60 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #60 (line in Coconut source)
            if _coconut.isinstance(dependency, AlwaysOutOfDate):  #60 (line in Coconut source)
                pass  #60 (line in Coconut source)
            elif _coconut.isinstance(dependency, DependsOn):  #60 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = dependency[1]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, IdentifierDependency) or _coconut.isinstance(_coconut_exhaustiveness_field_0, PatternDependency):  #60 (line in Coconut source)
                    pass  #60 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #60 (line in Coconut source)
            else:  #60 (line in Coconut source)
                _coconut.match_must_be_total(dependency)  #60 (line in Coconut source)
        if _coconut.isinstance(dependency, AlwaysOutOfDate):  #63 (line in Coconut source)
            return "AlwaysOutOfDate"  #63 (line in Coconut source)
        if _coconut.isinstance(dependency, DependsOn) and _coconut.isinstance(dependency.selector, IdentifierDependency) and _coconut.bool():  #65 (line in Coconut source)
            _coconut_case_kind_0 = dependency.kind  #65 (line in Coconut source)
            identifier = dependency.selector.identifier  #65 (line in Coconut source)
            return f"{show(_coconut_case_kind_0)} {show(identifier)}"  #66 (line in Coconut source)
        if _coconut.isinstance(dependency, DependsOn) and _coconut.isinstance(dependency.selector, PatternDependency) and _coconut.bool():  #67 (line in Coconut source)
            _coconut_case_kind_1 = dependency.kind  #67 (line in Coconut source)
            matching = dependency.selector.matching  #67 (line in Coconut source)
            return (f"{show(_coconut_case_kind_1)} of a pattern that matches {len(matching)}")  #68 (line in Coconut source)


        raise _coconut.NotImplementedError  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    @_coconut_match_params('1 dependency', {"dependency": 'Dependency', "return": 'str'})  #60 (line in Coconut source)
    def described(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
        """A dependency in a few words, however many things it's on."""  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, AlwaysOutOfDate):  #63 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is AlwaysOutOfDate and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, AlwaysOutOfDate, 'AlwaysOutOfDate', 0)  #63 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)

                return "AlwaysOutOfDate"  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if not TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0],  #64 (line in Coconut source)
                    DependsOn)) if _coconut_match_args_len == 1 else False  #65 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #64 (line in Coconut source)
                if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #64 (line in Coconut source)
                    if (not TYPE_CHECKING or  #64 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_2, DependsOn)):  #65 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is DependsOn and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, DependsOn, 'DependsOn', 2)  #64 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #64 (line in Coconut source)
                            _coconut_match_set_name_kind = _coconut_match_temp_3[0]  #64 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_3[1]  #64 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_4, IdentifierDependency):  #64 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is IdentifierDependency and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, IdentifierDependency, 'IdentifierDependency', 1)  #64 (line in Coconut source)
                                if _coconut_match_temp_5 is not None:  #64 (line in Coconut source)
                                    _coconut_match_set_name_identifier = _coconut_match_temp_5[0]  #64 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                        _coconut_match_check_0 = True  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #64 (line in Coconut source)
                    identifier = _coconut_match_set_name_identifier  #64 (line in Coconut source)

                    return f"{show(kind)} {show(identifier)}"  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #67 (line in Coconut source)
                if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #67 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, DependsOn)):  #67 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is DependsOn and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, DependsOn, 'DependsOn', 2)  #67 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #67 (line in Coconut source)
                            _coconut_match_set_name_kind = _coconut_match_temp_7[0]  #67 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[1]  #67 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_8, PatternDependency):  #67 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is PatternDependency and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, PatternDependency, 'PatternDependency', 2)  #67 (line in Coconut source)
                                if _coconut_match_temp_9 is not None:  #67 (line in Coconut source)
                                    _coconut_match_set_name_matching = _coconut_match_temp_9[1]  #67 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                        _coconut_match_check_0 = True  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #67 (line in Coconut source)
                    matching = _coconut_match_set_name_matching  #67 (line in Coconut source)

                    return (f"{show(kind)} of a pattern that matches {len(matching)}")  #68 (line in Coconut source)



        if _coconut_match_check_0 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def described', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




if TYPE_CHECKING:  #72 (line in Coconut source)
    def _selected(selector: DependencySelector) -> _coconut.typing.Iterable[Identifier]:  #72 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #72 (line in Coconut source)
            if _coconut.isinstance(selector, IdentifierDependency) or _coconut.isinstance(selector, PatternDependency):  #72 (line in Coconut source)
                pass  #72 (line in Coconut source)
            else:  #72 (line in Coconut source)
                _coconut.match_must_be_total(selector)  #72 (line in Coconut source)
        if _coconut.isinstance(selector, IdentifierDependency):  #74 (line in Coconut source)
            identifier = selector.identifier  #74 (line in Coconut source)
            return (identifier,)  #74 (line in Coconut source)
        if _coconut.isinstance(selector, PatternDependency):  #75 (line in Coconut source)
            matching = selector.matching  #75 (line in Coconut source)
            return matching  #75 (line in Coconut source)


        raise _coconut.NotImplementedError  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    @_coconut_match_params('1 selector', {"selector": 'DependencySelector', "return": '_coconut.typing.Iterable[Identifier]'})  #72 (line in Coconut source)
    def _selected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        if not _coconut_match_check_1:  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, IdentifierDependency):  #74 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is IdentifierDependency and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, IdentifierDependency, 'IdentifierDependency', 1)  #74 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_identifier = _coconut_match_temp_11[0]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_1 = True  #74 (line in Coconut source)
            if _coconut_match_check_1:  #74 (line in Coconut source)
                identifier = _coconut_match_set_name_identifier  #74 (line in Coconut source)

                return (identifier,)  #74 (line in Coconut source)

        if not _coconut_match_check_1:  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, PatternDependency):  #75 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is PatternDependency and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, PatternDependency, 'PatternDependency', 2)  #75 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_matching = _coconut_match_temp_13[1]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_1 = True  #75 (line in Coconut source)
            if _coconut_match_check_1:  #75 (line in Coconut source)
                matching = _coconut_match_set_name_matching  #75 (line in Coconut source)

                return matching  #75 (line in Coconut source)



        if _coconut_match_check_1 is False:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _selected', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




if TYPE_CHECKING:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def _updated(universe: _coconut.typing.Sequence[Identifier], dependency: Dependency) -> Maybe[Dependency]:  #78 (line in Coconut source)
        """A dependency, with what its pattern matches now, if that's changed."""  #78 (line in Coconut source)

        if _coconut.isinstance(dependency, DependsOn) and _coconut.isinstance(dependency.selector, PatternDependency) and _coconut.bool():  #81 (line in Coconut source)
            kind = dependency.kind  #81 (line in Coconut source)
            pattern = dependency.selector.pattern  #81 (line in Coconut source)
            matching = dependency.selector.matching  #81 (line in Coconut source)
            _coconut_where_now_0 = frozenset(filterMatches(pattern, universe))  #86 (line in Coconut source)
            return (Nothing()  #82 (line in Coconut source)
                if _coconut_where_now_0 == matching  #83 (line in Coconut source)
                else Just(DependsOn(kind, PatternDependency(pattern, _coconut_where_now_0))))  #84 (line in Coconut source)

        return Nothing()  #87 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('2 universe, dependency', {"universe": '_coconut.typing.Sequence[Identifier]', "dependency": 'Dependency', "return": 'Maybe[Dependency]'})  #78 (line in Coconut source)
    def _updated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """A dependency, with what its pattern matches now, if that's changed."""  #78 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        if not _coconut_match_check_2:  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("universe" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                _coconut_match_set_name_universe = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, DependsOn):  #81 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is DependsOn and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, DependsOn, 'DependsOn', 2)  #81 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #81 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_15[0]  #81 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[1]  #81 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, PatternDependency):  #81 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is PatternDependency and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, PatternDependency, 'PatternDependency', 2)  #81 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #81 (line in Coconut source)
                                _coconut_match_set_name_pattern = _coconut_match_temp_17[0]  #81 (line in Coconut source)
                                _coconut_match_set_name_matching = _coconut_match_temp_17[1]  #81 (line in Coconut source)
                                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                    _coconut_match_check_2 = True  #81 (line in Coconut source)
            if _coconut_match_check_2:  #81 (line in Coconut source)
                universe = _coconut_match_set_name_universe  #81 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #81 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #81 (line in Coconut source)
                matching = _coconut_match_set_name_matching  #81 (line in Coconut source)

                _coconut_where_now_0 = frozenset(filterMatches(pattern, universe))  #86 (line in Coconut source)
                if _coconut_where_now_0 == matching:  #82 (line in Coconut source)
                    return _coconut_tail_call_of(Nothing)()  #82 (line in Coconut source)
                return _coconut_tail_call_of(Just)(DependsOn(kind, PatternDependency(pattern, _coconut_where_now_0)))  #84 (line in Coconut source)


        if not _coconut_match_check_2:  #87 (line in Coconut source)
            if _coconut_match_args_len == 2:  #87 (line in Coconut source)
                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                    _coconut_match_check_2 = True  #87 (line in Coconut source)
            if _coconut_match_check_2:  #87 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #87 (line in Coconut source)



        if _coconut_match_check_2 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _updated', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




class _Changed(_coconut.NamedTuple("_Changed", [("content", 'Set[Identifier]'), ("metadata", 'Set[Identifier]')])):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('content', 'metadata')  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        content: Set[Identifier]  #90 (line in Coconut source)
        metadata: Set[Identifier]  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content, metadata,) = _coconut.data_field_getters(2)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content', 'metadata'))  #90 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    def _reason(changed: _Changed, dependency: Dependency) -> _coconut.typing.Optional[str]:  #93 (line in Coconut source)
        """Why something with a dependency has to be made again, or None if it doesn't."""  #93 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #93 (line in Coconut source)
            if _coconut.isinstance(dependency, AlwaysOutOfDate) or _coconut.isinstance(dependency, DependsOn):  #93 (line in Coconut source)
                pass  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                _coconut.match_must_be_total(dependency)  #93 (line in Coconut source)
        if _coconut.isinstance(dependency, AlwaysOutOfDate):  #96 (line in Coconut source)
            return "it always is"  #96 (line in Coconut source)
        if _coconut.isinstance(dependency, DependsOn):  #97 (line in Coconut source)
            kind = dependency.kind  #97 (line in Coconut source)
            selector = dependency.selector  #97 (line in Coconut source)
            those = changed.content if kind == KindContent() else changed.metadata  #98 (line in Coconut source)
            found = next((x for x in _selected(selector) if x in those), None)  #99 (line in Coconut source)
            return None if found is None else f"{show(found)} is out-of-date"  #100 (line in Coconut source)


        raise _coconut.NotImplementedError  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_match_params('2 changed, dependency', {"changed": '_Changed', "dependency": 'Dependency', "return": '_coconut.typing.Optional[str]'})  #93 (line in Coconut source)
    def _reason(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """Why something with a dependency has to be made again, or None if it doesn't."""  #93 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        if not _coconut_match_check_3:  #96 (line in Coconut source)
            if _coconut_match_args_len == 2:  #96 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, AlwaysOutOfDate):  #96 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is AlwaysOutOfDate and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, AlwaysOutOfDate, 'AlwaysOutOfDate', 0)  #96 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_3 = True  #96 (line in Coconut source)
            if _coconut_match_check_3:  #96 (line in Coconut source)

                return "it always is"  #96 (line in Coconut source)

        if not _coconut_match_check_3:  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("changed" not in _coconut_match_kwargs):  #97 (line in Coconut source)
                _coconut_match_set_name_changed = _coconut_match_args[0]  #97 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, DependsOn):  #97 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is DependsOn and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, DependsOn, 'DependsOn', 2)  #97 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_21[0]  #97 (line in Coconut source)
                        _coconut_match_set_name_selector = _coconut_match_temp_21[1]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_3 = True  #97 (line in Coconut source)
            if _coconut_match_check_3:  #97 (line in Coconut source)
                changed = _coconut_match_set_name_changed  #97 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #97 (line in Coconut source)
                selector = _coconut_match_set_name_selector  #97 (line in Coconut source)

                those = changed.content if kind == KindContent() else changed.metadata  #98 (line in Coconut source)
                found = next((x for x in _selected(selector) if x in those), None)  #99 (line in Coconut source)
                return None if found is None else f"{show(found)} is out-of-date"  #100 (line in Coconut source)



        if _coconut_match_check_3 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reason', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




@_coconut_tco  #103 (line in Coconut source)
def _spread(  #103 (line in Coconut source)
    changed: _Changed,  #104 (line in Coconut source)
    facts: DependencyFacts,  #105 (line in Coconut source)
    todo: _coconut.typing.Sequence[Identifier],  #106 (line in Coconut source)
    logs: T.Tuple[str, ...]) -> (  #107 (line in Coconut source)
    _coconut.typing.Tuple[Set[Identifier], T.Tuple[str, ...]]):  #108 (line in Coconut source)
    """What's out of date because something that it was made from is, and so on."""  #109 (line in Coconut source)
    # (many have the same dependencies, such as all of the pages of tags)
    why = {  #111 (line in Coconut source)
        dependency: _reason(changed, dependency)  #112 (line in Coconut source)
        for dependency in frozenset(flatten((facts.get(x, ()) for x in todo)))}  #113 (line in Coconut source)
    reasons = [  #115 (line in Coconut source)
        (x, next(filter((_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ())), map(why.__getitem__, facts.get(x, ()))), None))  #116 (line in Coconut source)
        for x in todo]  #117 (line in Coconut source)
    found = frozenset((x for x, reason in reasons if reason is not None))  #119 (line in Coconut source)
    if not found:  #120 (line in Coconut source)
        return changed.content, logs  #121 (line in Coconut source)
    return _coconut_tail_call_of(_spread)(  #122 (line in Coconut source)
        _Changed(changed.content | found, changed.metadata),  #123 (line in Coconut source)
        facts,  #124 (line in Coconut source)
        [x for x in todo if x not in found],  #125 (line in Coconut source)
        (*logs, *(  #126 (line in Coconut source)
            f"{show(x)} is out-of-date because {reason}"  #127 (line in Coconut source)
            for x, reason in reasons if reason is not None)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spread)  #103 (line in Coconut source)


def outOfDate(  #133 (line in Coconut source)
    universe: _coconut.typing.Sequence[Identifier],  #134 (line in Coconut source)
    content: Set[Identifier],  #135 (line in Coconut source)
    metadata: Set[Identifier],  #136 (line in Coconut source)
    facts: DependencyFacts) -> (  #137 (line in Coconut source)
    _coconut.typing.Tuple[Set[Identifier], DependencyFacts, T.List[str]]):  #138 (line in Coconut source)
    """
    outOfDate :: [Identifier] -> Set Identifier -> Set Identifier -> DependencyFacts -> (Set Identifier, DependencyFacts, [String])
    -- given everything there is, those whose content and whose metadata has
    --  changed, and what each depended on the last time: those that have to
    --  be made again, what each depends on now, and why
    """  #144 (line in Coconut source)
    new = [x for x in universe if x not in facts]  #145 (line in Coconut source)
    now = {  #146 (line in Coconut source)
        dependency: _updated(universe, dependency)  #147 (line in Coconut source)
        for dependency in frozenset(flatten(facts.values()))}  #148 (line in Coconut source)
    updates = {  #150 (line in Coconut source)
        x: [(dependency, now[dependency]) for dependency in dependencies]  #151 (line in Coconut source)
        for x, dependencies in facts.items()}  #152 (line in Coconut source)
    patterns = [  #154 (line in Coconut source)
        x  #155 (line in Coconut source)
        for x, pairs in updates.items()  #156 (line in Coconut source)
        if any(((isinstance)(update, Just) for _, update in pairs))]  #157 (line in Coconut source)
    newFacts: DependencyFacts = frozendict({  #159 (line in Coconut source)
        x: tuple(  #160 (line in Coconut source)
            (update.x if (isinstance)(update, Just) else dependency  #161 (line in Coconut source)
            for dependency, update in pairs))  #162 (line in Coconut source)
        for x, pairs in updates.items()})  #164 (line in Coconut source)
    found, logs = _spread(  #166 (line in Coconut source)
        _Changed(content | frozenset(new) | frozenset(patterns), metadata),  #167 (line in Coconut source)
        newFacts,  #168 (line in Coconut source)
        [x for x in universe if x not in content], (  #169 (line in Coconut source)
            *(f"{show(x)} is out-of-date because it is new" for x in new),  #171 (line in Coconut source)
            *(f"{show(x)} is out-of-date because a pattern changed" for x in patterns)))  #172 (line in Coconut source)
    return found, newFacts, list(logs)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outOfDate)  #133 (line in Coconut source)


__all__ = [  #178 (line in Coconut source)
    "DependencySelector",  #179 (line in Coconut source)
    "PatternDependency",  #180 (line in Coconut source)
    "IdentifierDependency",  #181 (line in Coconut source)
    "DependencyKind",  #182 (line in Coconut source)
    "KindContent",  #183 (line in Coconut source)
    "KindMetadata",  #184 (line in Coconut source)
    "Dependency",  #185 (line in Coconut source)
    "DependsOn",  #186 (line in Coconut source)
    "AlwaysOutOfDate",  #187 (line in Coconut source)
    "DependencyFacts",  #188 (line in Coconut source)
    "contentDependency",  #189 (line in Coconut source)
    "metadataDependency",  #190 (line in Coconut source)
    "described",  #191 (line in Coconut source)
    "outOfDate"]  #192 (line in Coconut source)
