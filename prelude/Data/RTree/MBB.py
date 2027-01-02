#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7b80768a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/RTree/MBB.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.RTree.MBB (the data-r-tree package): minimal bounding boxes, the rectangles
that an R-tree finds things by.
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



from prelude.base.deriving import deriving  #6 (line in Coconut source)
from prelude.base.deriving import Ord  #6 (line in Coconut source)
from prelude.base.show import showParen  #7 (line in Coconut source)
from prelude.base.show import showPrec  #7 (line in Coconut source)
from prelude.base.types import error  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)


@deriving(Ord)  #11 (line in Coconut source)
class MBB(_coconut.NamedTuple("MBB", [("ulx", 'float'), ("uly", 'float'), ("brx", 'float'), ("bry", 'float')])):  #12 (line in Coconut source)
    """
    data MBB = MBB {getUlx :: Double, getUly :: Double, getBrx :: Double, getBry :: Double}
    -- from the corner with the least coordinates to the one with the greatest
    """  #16 (line in Coconut source)

    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ('ulx', 'uly', 'brx', 'bry')  #12 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #12 (line in Coconut source)
    def __eq__(self, other):  #12 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        ulx: float  #12 (line in Coconut source)
        uly: float  #12 (line in Coconut source)
        brx: float  #12 (line in Coconut source)
        bry: float  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #12 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #12 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ulx, uly, brx, bry,) = _coconut.data_field_getters(4)  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)

    @_coconut_tco  #18 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #18 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, (_coconut_left_section(_coconut.operator.add, "mbb " + " ".join([showPrec(11, x) for x in self]))))  #19 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ulx', 'uly', 'brx', 'bry'))  #19 (line in Coconut source)

@_coconut_tco  #22 (line in Coconut source)
def mbb(ulx: float, uly: float, brx: float, bry: float) -> MBB:  #22 (line in Coconut source)
    """
    mbb :: Double -> Double -> Double -> Double -> MBB
    -- the first two are a corner that's no greater than the other, which
    --  isn't checked (see isValidMBB)
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of(MBB)(float(ulx), float(uly), float(brx), float(bry))  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mbb)  #22 (line in Coconut source)


def isValidMBB(box: MBB) -> bool:  #31 (line in Coconut source)
    """
    isValidMBB :: MBB -> Bool
    """  #34 (line in Coconut source)
    return box.ulx <= box.brx and box.uly <= box.bry  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValidMBB)  #31 (line in Coconut source)


def isPointMBB(box: MBB) -> bool:  #38 (line in Coconut source)
    """
    isPointMBB :: MBB -> Bool
    """  #41 (line in Coconut source)
    return box.ulx == box.brx and box.uly == box.bry  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPointMBB)  #38 (line in Coconut source)


def area(box: MBB) -> float:  #45 (line in Coconut source)
    """
    area :: MBB -> Double
    """  #48 (line in Coconut source)
    return (box.brx - box.ulx) * (box.bry - box.uly)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(area)  #45 (line in Coconut source)


def containsMBB(box: MBB, other: MBB) -> bool:  #52 (line in Coconut source)
    """
    containsMBB :: MBB -> MBB -> Bool
    -- whether the second one is inside of the first
    """  #56 (line in Coconut source)
    return (  #57 (line in Coconut source)
        box.ulx <= other.ulx  #58 (line in Coconut source)
        and box.uly <= other.uly  #59 (line in Coconut source)
        and box.brx >= other.brx  #60 (line in Coconut source)
        and box.bry >= other.bry)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(containsMBB)  #52 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def unionMBB(box: MBB, other: MBB) -> MBB:  #65 (line in Coconut source)
    """
    unionMBB :: MBB -> MBB -> MBB
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(MBB)(  #69 (line in Coconut source)
        min(box.ulx, other.ulx),  #70 (line in Coconut source)
        min(box.uly, other.uly),  #71 (line in Coconut source)
        max(box.brx, other.brx),  #72 (line in Coconut source)
        max(box.bry, other.bry))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionMBB)  #65 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def unionsMBB(boxes: _coconut.typing.Iterable[MBB]) -> MBB:  #77 (line in Coconut source)
    """
    unionsMBB :: [MBB] -> MBB
    """  #80 (line in Coconut source)
    _coconut_where_found_0 = list(boxes)  #82 (line in Coconut source)


    if _coconut_where_found_0:  #81 (line in Coconut source)
        return reduce(unionMBB, _coconut_where_found_0)  #81 (line in Coconut source)
    return _coconut_tail_call_of(error)("unionsMBB: []")  #81 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionsMBB)  #77 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def intersectMBB(box: MBB, other: MBB) -> Maybe[MBB]:  #85 (line in Coconut source)
    """
    intersectMBB :: MBB -> MBB -> Maybe MBB
    -- also if they only touch
    """  #89 (line in Coconut source)
    _coconut_where_common_0 = MBB(  #91 (line in Coconut source)
        max(box.ulx, other.ulx),  #92 (line in Coconut source)
        max(box.uly, other.uly),  #93 (line in Coconut source)
        min(box.brx, other.brx),  #94 (line in Coconut source)
        min(box.bry, other.bry))  #95 (line in Coconut source)


    if isValidMBB(_coconut_where_common_0):  #90 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_common_0)  #90 (line in Coconut source)
    return nothing  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectMBB)  #85 (line in Coconut source)


def _touches(box: MBB, other: MBB) -> bool:  #99 (line in Coconut source)
    """Whether two boxes have anything in common, without making it."""  #100 (line in Coconut source)
    return (  #101 (line in Coconut source)
        box.ulx <= other.brx  #102 (line in Coconut source)
        and other.ulx <= box.brx  #103 (line in Coconut source)
        and box.uly <= other.bry  #104 (line in Coconut source)
        and other.uly <= box.bry)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_touches)  #99 (line in Coconut source)


__all__ = [  #109 (line in Coconut source)
    "MBB",  #110 (line in Coconut source)
    "mbb",  #111 (line in Coconut source)
    "area",  #112 (line in Coconut source)
    "containsMBB",  #113 (line in Coconut source)
    "unionMBB",  #114 (line in Coconut source)
    "unionsMBB",  #115 (line in Coconut source)
    "intersectMBB",  #116 (line in Coconut source)
    "isValidMBB",  #117 (line in Coconut source)
    "isPointMBB"]  #118 (line in Coconut source)
