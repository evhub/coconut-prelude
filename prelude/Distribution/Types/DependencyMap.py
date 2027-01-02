#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5e704c2c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/DependencyMap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.DependencyMap: dependencies on packages, one for each.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Distribution.Types.Dependency import Dependency  #7 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LibraryName  #8 (line in Coconut source)
from prelude.Distribution.Types.PackageName import PackageName  #9 (line in Coconut source)
from prelude.Distribution.Types.PackageVersionConstraint import PackageVersionConstraint  #10 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import VersionRange  #11 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import intersectVersionRanges  #11 (line in Coconut source)

if TYPE_CHECKING:  #16 (line in Coconut source)
    _Needed = _coconut.TypeAliasType("_Needed", '(_coconut.typing.Tuple[VersionRange, frozenset[LibraryName]])')  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _Needed = _coconut_type_alias('_Needed', '(_coconut.typing.Tuple[VersionRange, frozenset[LibraryName]])', _coconut.globals())  #16 (line in Coconut source)



class DependencyMap(_coconut.NamedTuple("DependencyMap", [("packages", 'T.Mapping[PackageName, _Needed]')])):  #19 (line in Coconut source)
    """
    newtype DependencyMap = DependencyMap
        { unDependencyMap :: Map PackageName (VersionRange, NonEmptySet LibraryName) }
        deriving (Show, Read, Eq)
    """  #24 (line in Coconut source)

    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('packages',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        packages: T.Mapping[PackageName, _Needed]  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (packages,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

    @_coconut_tco  #26 (line in Coconut source)
    def __mappend__(self, other: DependencyMap) -> DependencyMap:  #26 (line in Coconut source)
        return _coconut_tail_call_of(toDepMap)([*fromDepMap(other), *fromDepMap(self)])  #27 (line in Coconut source)


    @staticmethod  #29 (line in Coconut source)
    def __mempty__() -> DependencyMap:  #30 (line in Coconut source)
        return DependencyMap(frozendict())  #30 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('packages',))  #30 (line in Coconut source)

def _both(a: _Needed, b: _Needed) -> _Needed:  #33 (line in Coconut source)
    # the newer one goes first
    return (intersectVersionRanges(b[0], a[0]), a[1] | b[1])  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #33 (line in Coconut source)


def toDepMap(dependencies: _coconut.typing.Iterable[Dependency]) -> DependencyMap:  #38 (line in Coconut source)
    """
    toDepMap :: [Dependency] -> DependencyMap
    """  #41 (line in Coconut source)
    return DependencyMap(frozendict(  #42 (line in Coconut source)
        collectby(_coconut.operator.itemgetter((0)), dependencies, _coconut_base_compose((_coconut.operator.itemgetter((_coconut.slice(1, None)))), (tuple, 0, False)), reduce_func=_both)))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDepMap)  #38 (line in Coconut source)


def fromDepMap(dependencies: DependencyMap) -> _coconut.typing.Sequence[Dependency]:  #47 (line in Coconut source)
    """
    fromDepMap :: DependencyMap -> [Dependency]
    """  #50 (line in Coconut source)
    return [  #51 (line in Coconut source)
        Dependency(name, *needed)  #52 (line in Coconut source)
        for name, needed in sorted(dependencies.packages.items(), key=_coconut.operator.itemgetter((0)))]  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromDepMap)  #47 (line in Coconut source)


def _constrained(  #57 (line in Coconut source)
    packages: T.Mapping[PackageName, _Needed],  #58 (line in Coconut source)
    constraint: PackageVersionConstraint  #59 (line in Coconut source)
    ) -> T.Mapping[PackageName, _Needed]:  #60 (line in Coconut source)
    _coconut_where_name_0 = constraint.package  #72 (line in Coconut source)


    return ({  #61 (line in Coconut source)
            **packages,  #63 (line in Coconut source)
            _coconut_where_name_0: (  #64 (line in Coconut source)
                intersectVersionRanges(packages[_coconut_where_name_0][0], constraint.range),  #65 (line in Coconut source)
                packages[_coconut_where_name_0][1])} if  #66 (line in Coconut source)
        _coconut_where_name_0 in packages  #69 (line in Coconut source)
        else packages)  #70 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constrained)  #57 (line in Coconut source)


def constrainBy(  #75 (line in Coconut source)
    dependencies: DependencyMap,  #76 (line in Coconut source)
    constraints: _coconut.typing.Iterable[PackageVersionConstraint]  #77 (line in Coconut source)
    ) -> DependencyMap:  #78 (line in Coconut source)
    """
    constrainBy :: DependencyMap -> [PackageVersionConstraint] -> DependencyMap
    -- narrows the versions of packages that it has
    """  #82 (line in Coconut source)
    return DependencyMap(  #83 (line in Coconut source)
        frozendict(reduce(_constrained, constraints, dependencies.packages)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constrainBy)  #75 (line in Coconut source)


__all__ = [  #88 (line in Coconut source)
    "constrainBy",  #89 (line in Coconut source)
    "DependencyMap",  #90 (line in Coconut source)
    "fromDepMap",  #91 (line in Coconut source)
    "toDepMap"]  #92 (line in Coconut source)
