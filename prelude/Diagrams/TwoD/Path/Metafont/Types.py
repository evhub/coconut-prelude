#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xff116d6e

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/Diagrams/TwoD/Path/Metafont/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Path.Metafont.Types (the diagrams-contrib package): what
METAFONT's paths are made of. What can be missing is None here.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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

from prelude.Control.Lens.Lens import lens  #8 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #9 (line in Coconut source)
from prelude.Diagrams.Direction import Direction  #10 (line in Coconut source)
from prelude.Linear.Affine import Point  #11 (line in Coconut source)


class _coconut_union_PathDir(_coconut.union_base):  #14 (line in Coconut source)
    """
    data PathDir n = PathDirCurl n | PathDirDir (Dir n)
    -- how a path ends: with some of the curvature that it has next to the end, or in a direction
    """  #18 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PathDirCurl], _coconut.typing.Type[PathDirDir]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PathDir]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('PathDirCurl', 'PathDirDir')  #14 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PathDir = _coconut.class_named(_coconut_py_str('PathDir'))(_coconut_union_PathDir)  #14 (line in Coconut source)
class PathDirCurl(_coconut_union_PathDir, _coconut.NamedTuple("PathDirCurl", [("curl", 'float')]), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('curl',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        curl: float  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (curl,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('curl',))  #19 (line in Coconut source)
class PathDirDir(_coconut_union_PathDir, _coconut.NamedTuple("PathDirDir", [("toward", 'Direction')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('toward',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        toward: Direction  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (toward,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('toward',))  #20 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    PathDir: _coconut.typing.TypeAlias = PathDirCurl | PathDirDir  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_PathDir.__union_variants__ = (PathDirCurl, PathDirDir)  #14 (line in Coconut source)
    _coconut_union_PathDir.__union__ = _coconut_union_PathDir  #14 (line in Coconut source)
    PathDir = _coconut_union_PathDir  #14 (line in Coconut source)

def isCurl(d: PathDir) -> bool:  #23 (line in Coconut source)
    """
    isCurl :: PathDir n -> Bool
    """  #26 (line in Coconut source)
    return (_coconut.isinstance)(d, PathDirCurl)  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCurl)  #23 (line in Coconut source)


class _coconut_union_Tension(_coconut.union_base):  #30 (line in Coconut source)
    """
    data Tension n = TensionAmt n | TensionAtLeast n
    -- where the second is more if there would be an inflection
    """  #34 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TensionAmt], _coconut.typing.Type[TensionAtLeast]], ...]]'  #30 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tension]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('TensionAmt', 'TensionAtLeast')  #30 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Tension = _coconut.class_named(_coconut_py_str('Tension'))(_coconut_union_Tension)  #30 (line in Coconut source)
class TensionAmt(_coconut_union_Tension, _coconut.NamedTuple("TensionAmt", [("amount", 'float')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('amount',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        amount: float  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #35 (line in Coconut source)
class TensionAtLeast(_coconut_union_Tension, _coconut.NamedTuple("TensionAtLeast", [("amount", 'float')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('amount',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        amount: float  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #36 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    Tension: _coconut.typing.TypeAlias = TensionAmt | TensionAtLeast  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_Tension.__union_variants__ = (TensionAmt, TensionAtLeast)  #30 (line in Coconut source)
    _coconut_union_Tension.__union__ = _coconut_union_Tension  #30 (line in Coconut source)
    Tension = _coconut_union_Tension  #30 (line in Coconut source)

def getTension(t: Tension) -> float:  #39 (line in Coconut source)
    """
    getTension :: Tension n -> n
    """  #42 (line in Coconut source)
    return t.amount  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTension)  #39 (line in Coconut source)


class TJ(_coconut.NamedTuple("TJ", [("t1", 'Tension'), ("t2", 'Tension')])):  #46 (line in Coconut source)
    """
    data TensionJoin n = TJ {_t1 :: Tension n, _t2 :: Tension n}
    """  #49 (line in Coconut source)


    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('t1', 't2')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        t1: Tension  #46 (line in Coconut source)
        t2: Tension  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (t1, t2,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('t1', 't2'))  #46 (line in Coconut source)

class CJ(_coconut.NamedTuple("CJ", [("c1", 'Point'), ("c2", 'Point')])):  #52 (line in Coconut source)
    """
    data ControlJoin n = CJ {_c1 :: P2 n, _c2 :: P2 n}
    """  #55 (line in Coconut source)


    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('c1', 'c2')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        c1: Point  #52 (line in Coconut source)
        c2: Point  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (c1, c2,) = _coconut.data_field_getters(2)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('c1', 'c2'))  #52 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    TensionJoin = _coconut.TypeAliasType("TensionJoin", 'TJ')  # type: _coconut.typing.TypeAlias  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    TensionJoin = _coconut_type_alias('TensionJoin', 'TJ', _coconut.globals())  #58 (line in Coconut source)

if TYPE_CHECKING:  #59 (line in Coconut source)
    ControlJoin = _coconut.TypeAliasType("ControlJoin", 'CJ')  # type: _coconut.typing.TypeAlias  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    ControlJoin = _coconut_type_alias('ControlJoin', 'CJ', _coconut.globals())  #59 (line in Coconut source)


#: type BasicJoin n = Either (TensionJoin n) (ControlJoin n)
if TYPE_CHECKING:  #62 (line in Coconut source)
    BasicJoin = _coconut.TypeAliasType("BasicJoin", '_coconut.typing.Union[TJ, CJ]')  # type: _coconut.typing.TypeAlias  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    BasicJoin = _coconut_type_alias('BasicJoin', '_coconut.typing.Union[TJ, CJ]', _coconut.globals())  #62 (line in Coconut source)



class PJ(_coconut.NamedTuple("PJ", [("d1", 'T.Any'), ("j", 'T.Any'), ("d2", 'T.Any')])):  #65 (line in Coconut source)
    """
    data PathJoin d j = PJ {_d1 :: d, _j :: j, _d2 :: d}
    -- a monoid, where anything that the second has goes before the first's
    """  #69 (line in Coconut source)

    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('d1', 'j', 'd2')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        d1: T.Any  #65 (line in Coconut source)
        j: T.Any  #65 (line in Coconut source)
        d2: T.Any  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (d1, j, d2,) = _coconut.data_field_getters(3)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    def __new__(cls, d1: T.Any=None, j: T.Any=None, d2: T.Any=None):  #65 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (d1, j, d2))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #65 (line in Coconut source)
        _field_defaults = {"d1": __new__.__defaults__[0], "j": __new__.__defaults__[1], "d2": __new__.__defaults__[2]}  #65 (line in Coconut source)

    def __mappend__(self, other: PJ) -> PJ:  #71 (line in Coconut source)
        return PJ(  #71 (line in Coconut source)
            *(y if x is None else x for x, y in zip(other, self)))  #72 (line in Coconut source)


    @staticmethod  #75 (line in Coconut source)
    def __mempty__() -> PJ:  #76 (line in Coconut source)
        return PJ()  #76 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('d1', 'j', 'd2'))  #76 (line in Coconut source)

if TYPE_CHECKING:  #79 (line in Coconut source)
    PathJoin = _coconut.TypeAliasType("PathJoin", 'PJ')  # type: _coconut.typing.TypeAlias  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    PathJoin = _coconut_type_alias('PathJoin', 'PJ', _coconut.globals())  #79 (line in Coconut source)



class MFS(_coconut.NamedTuple("MFS", [("x1", 'Point'), ("pj", 'PathJoin'), ("x2", 'Point')])):  #82 (line in Coconut source)
    """
    data MetafontSegment d j n = MFS {_x1 :: P2 n, _pj :: PathJoin d j, _x2 :: P2 n}
    """  #85 (line in Coconut source)


    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('x1', 'pj', 'x2')  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        x1: Point  #82 (line in Coconut source)
        pj: PathJoin  #82 (line in Coconut source)
        x2: Point  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x1, pj, x2,) = _coconut.data_field_getters(3)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x1', 'pj', 'x2'))  #82 (line in Coconut source)

if TYPE_CHECKING:  #88 (line in Coconut source)
    MetafontSegment = _coconut.TypeAliasType("MetafontSegment", 'MFS')  # type: _coconut.typing.TypeAlias  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    MetafontSegment = _coconut_type_alias('MetafontSegment', 'MFS', _coconut.globals())  #88 (line in Coconut source)



class MFPath(_coconut.NamedTuple("MFPath", [("loop", 'bool'), ("segs", '_coconut.typing.Sequence[MetafontSegment]')])):  #91 (line in Coconut source)
    """
    data MFPath d j n = MFP {_loop :: Bool, _segs :: [MetafontSegment d j n]}
    """  #94 (line in Coconut source)


    #: MFP :: Bool -> [MetafontSegment d j n] -> MFPath d j n
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('loop', 'segs')  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        loop: bool  #91 (line in Coconut source)
        segs: _coconut.typing.Sequence[MetafontSegment]  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (loop, segs,) = _coconut.data_field_getters(2)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('loop', 'segs'))  #91 (line in Coconut source)

MFP = MFPath  #98 (line in Coconut source)


class MFPathData(_coconut.NamedTuple("MFPathData", [("parts", '_coconut.typing.Sequence[(_coconut.typing.Union[Point, PathJoin, None])]')])):  #101 (line in Coconut source)
    """
    data MFPathData a n where
      MFPathCycle :: MFPathData P n
      MFPathEnd :: P2 n -> MFPathData P n
      MFPathPt :: P2 n -> MFPathData J n -> MFPathData P n
      MFPathJoin :: PathJoin (Maybe (PathDir n)) (Maybe (BasicJoin n)) -> MFPathData P n -> MFPathData J n
    -- points with joins between them, ending with None if it's a cycle. It's
    --  only a list here, so that operators can put it together from either side
    """  #110 (line in Coconut source)


    #: plainJoin :: BasicJoin n
    #: -- METAFONT's ".."
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('parts',)  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        parts: _coconut.typing.Sequence[(_coconut.typing.Union[Point, PathJoin, None])]  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts,) = _coconut.data_field_getters(1)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts',))  #101 (line in Coconut source)

plainJoin = TJ(TensionAmt(1), TensionAmt(1))  #115 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _field(name: str) -> Lens:  #118 (line in Coconut source)
    return _coconut_tail_call_of(lens)(  #118 (line in Coconut source)
        lambda x: getattr(x, name), lambda x, value: x._replace(**{name: value}))  #119 (line in Coconut source)


#: d1, d2 :: Lens' (PathJoin d j) d
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #118 (line in Coconut source)


d1 = _field("d1")  #124 (line in Coconut source)
d2 = _field("d2")  #125 (line in Coconut source)

#: j :: Lens' (PathJoin d j) j
j = _field("j")  #128 (line in Coconut source)

#: t1, t2 :: Lens' (TensionJoin n) (Tension n)
t1 = _field("t1")  #131 (line in Coconut source)
t2 = _field("t2")  #132 (line in Coconut source)

#: c1, c2 :: Lens' (ControlJoin n) (P2 n)
c1 = _field("c1")  #135 (line in Coconut source)
c2 = _field("c2")  #136 (line in Coconut source)

#: x1, x2 :: Lens' (MetafontSegment d j n) (P2 n)
x1 = _field("x1")  #139 (line in Coconut source)
x2 = _field("x2")  #140 (line in Coconut source)

#: pj :: Lens' (MetafontSegment d j n) (PathJoin d j)
pj = _field("pj")  #143 (line in Coconut source)

#: loop :: Lens' (MFPath d j n) Bool
loop = _field("loop")  #146 (line in Coconut source)

#: segs :: Lens' (MFPath d j n) [MetafontSegment d j n]
segs = _field("segs")  #149 (line in Coconut source)


__all__ = [  #152 (line in Coconut source)
    "BasicJoin",  #153 (line in Coconut source)
    "c1",  #154 (line in Coconut source)
    "c2",  #155 (line in Coconut source)
    "CJ",  #156 (line in Coconut source)
    "ControlJoin",  #157 (line in Coconut source)
    "d1",  #158 (line in Coconut source)
    "d2",  #159 (line in Coconut source)
    "getTension",  #160 (line in Coconut source)
    "isCurl",  #161 (line in Coconut source)
    "j",  #162 (line in Coconut source)
    "loop",  #163 (line in Coconut source)
    "MetafontSegment",  #164 (line in Coconut source)
    "MFP",  #165 (line in Coconut source)
    "MFPath",  #166 (line in Coconut source)
    "MFPathData",  #167 (line in Coconut source)
    "MFS",  #168 (line in Coconut source)
    "PathDir",  #169 (line in Coconut source)
    "PathDirCurl",  #170 (line in Coconut source)
    "PathDirDir",  #171 (line in Coconut source)
    "PathJoin",  #172 (line in Coconut source)
    "pj",  #173 (line in Coconut source)
    "PJ",  #174 (line in Coconut source)
    "plainJoin",  #175 (line in Coconut source)
    "segs",  #176 (line in Coconut source)
    "t1",  #177 (line in Coconut source)
    "t2",  #178 (line in Coconut source)
    "Tension",  #179 (line in Coconut source)
    "TensionAmt",  #180 (line in Coconut source)
    "TensionAtLeast",  #181 (line in Coconut source)
    "TensionJoin",  #182 (line in Coconut source)
    "TJ",  #183 (line in Coconut source)
    "x1",  #184 (line in Coconut source)
    "x2"]  #185 (line in Coconut source)
