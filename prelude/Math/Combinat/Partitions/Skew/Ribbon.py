#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdfefc69b

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../../prelude-source/Math/Combinat/Partitions/Skew/Ribbon.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.Partitions.Skew.Ribbon: corners of partitions, and the ribbons
that can be taken off or put onto them: connected skew partitions with no 2x2 square.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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

from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import diffSequence  #10 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import Partition  #10 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import partitionHeight  #10 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import partitionWidth  #10 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Skew import mkSkewPartition  #13 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Skew import skewPartitionElements  #13 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Skew import SkewPartition  #13 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    Box = _coconut.TypeAliasType("Box", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    Box = _coconut_type_alias('Box', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #18 (line in Coconut source)



# Corners:


def outerCornerBoxes(p: Partition) -> T.List[Box]:  #24 (line in Coconut source)
    """
    outerCornerBoxes :: Partition -> [(Int, Int)]
    -- the boxes that can be taken away, from the top
    """  #28 (line in Coconut source)
    return [  #29 (line in Coconut source)
        (row, part)  #30 (line in Coconut source)
        for row, (part, more) in enumerate(zip(p.parts, diffSequence(p)), start=1)  #31 (line in Coconut source)
        if more]  #32 (line in Coconut source)


# outerCorners :: Partition -> [(Int, Int)]
#: the corners that stick out, as coordinates of points, which are those of boxes to the
#: top left of them
if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerCornerBoxes)  #24 (line in Coconut source)


outerCorners = outerCornerBoxes  #39 (line in Coconut source)


def innerCornerBoxes(p: Partition) -> T.List[Box]:  #42 (line in Coconut source)
    """
    innerCornerBoxes :: Partition -> [(Int, Int)]
    -- the boxes with others below and to the right of them, but none to the bottom right
    """  #46 (line in Coconut source)
    return [  #47 (line in Coconut source)
        (row, after)  #48 (line in Coconut source)
        for row, (part, after) in enumerate(windowsof(2, p.parts), start=1)  #49 (line in Coconut source)
        if part > after]  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerCornerBoxes)  #42 (line in Coconut source)


def extendedInnerCorners(p: Partition) -> T.List[Box]:  #54 (line in Coconut source)
    """
    extendedInnerCorners :: Partition -> [(Int, Int)]
    -- the corners that go in, as coordinates of points, from (0, the first part) to
    -- (the number of parts, 0)
    """  #59 (line in Coconut source)
    return [(0, partitionHeight(p)),] + innerCornerBoxes(Partition((*p.parts, 0)))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extendedInnerCorners)  #54 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def extendedCornerSequence(p: Partition) -> T.List[Box]:  #63 (line in Coconut source)
    """
    extendedCornerSequence :: Partition -> [(Int, Int)]
    -- the inner and outer corners in turn, starting and ending with inner ones
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(_interleave)(extendedInnerCorners(p), outerCorners(p))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extendedCornerSequence)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def cornerBoxSequence(p: Partition) -> T.List[Box]:  #71 (line in Coconut source)
    """
    cornerBoxSequence :: Partition -> [(Int, Int)]
    -- the outer and inner corners' boxes in turn, starting and ending with outer ones
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(_interleave)(outerCornerBoxes(p), innerCornerBoxes(p))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cornerBoxSequence)  #71 (line in Coconut source)


def _interleave(xs: T.List[Box], ys: T.List[Box]) -> T.List[Box]:  #79 (line in Coconut source)
    return [  #80 (line in Coconut source)
        box for pair in zip_longest(xs, ys) for box in pair if box is not None]  #81 (line in Coconut source)


# Ribbons:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interleave)  #79 (line in Coconut source)


@deriving(Ord)  #88 (line in Coconut source)
class Ribbon(_coconut.NamedTuple("Ribbon", [("rbShape", 'SkewPartition'), ("rbLength", 'int'), ("rbHeight", 'int'), ("rbWidth", 'int')])):  #89 (line in Coconut source)
    """
    data Ribbon =
        Ribbon {rbShape :: SkewPartition, rbLength :: Int, rbHeight :: Int, rbWidth :: Int}
    -- whose height and width are one less than how many rows and columns it's in
    """  #99 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('rbShape', 'rbLength', 'rbHeight', 'rbWidth')  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        rbShape: SkewPartition  #89 (line in Coconut source)
        rbLength: int  #89 (line in Coconut source)
        rbHeight: int  #89 (line in Coconut source)
        rbWidth: int  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rbShape, rbLength, rbHeight, rbWidth,) = _coconut.data_field_getters(4)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    __record_syntax__ = True  #100 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rbShape', 'rbLength', 'rbHeight', 'rbWidth'))  #100 (line in Coconut source)

def isRibbon(skew: SkewPartition) -> bool:  #103 (line in Coconut source)
    """
    isRibbon :: SkewPartition -> Bool
    """  #106 (line in Coconut source)
    # (it has exactly one box in each of the diagonals that it goes through)
    _coconut_where_diagonals_0 = sorted((x - y for y, x in skewPartitionElements(skew)))  #111 (line in Coconut source)


    return bool(_coconut_where_diagonals_0) and _coconut_where_diagonals_0 == list(  #108 (line in Coconut source)
        range(_coconut_where_diagonals_0[0], _coconut_where_diagonals_0[0] + len(_coconut_where_diagonals_0)))  #109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRibbon)  #103 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def toRibbon(skew: SkewPartition) -> Maybe[Ribbon]:  #114 (line in Coconut source)
    """
    toRibbon :: SkewPartition -> Maybe Ribbon
    """  #117 (line in Coconut source)
    if isRibbon(skew):  #118 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_measured(skew))  #118 (line in Coconut source)
    return nothing  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRibbon)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _measured(skew: SkewPartition) -> Ribbon:  #121 (line in Coconut source)
    _coconut_where_boxes_0 = skewPartitionElements(skew)  #125 (line in Coconut source)


    # (A ribbon is taken off a partition by taking the same number away from one of the numbers
    #  part + how many parts are after it, which are all different, if that isn't one of them yet.
    #  Haskell goes along the partition's border instead, and has them in another order)
    return _coconut_tail_call_of(Ribbon)(  #122 (line in Coconut source)
        skew, len(_coconut_where_boxes_0), len({_coconut_obj[0] for _coconut_obj in _coconut_where_boxes_0}) - 1, len({_coconut_obj[1] for _coconut_obj in _coconut_where_boxes_0}) - 1)  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_measured)  #121 (line in Coconut source)


def _beads(p: Partition, length: int) -> T.Tuple[int, ...]:  #131 (line in Coconut source)
    """Those numbers, for as many parts as there are if some that are 0 are included."""  #132 (line in Coconut source)
    return tuple(  #133 (line in Coconut source)
        (part + length - i  #134 (line in Coconut source)
        for i, part in zip_longest(range(1, length + 1), p.parts, fillvalue=0)))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beads)  #131 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _from_beads(beads: _coconut.typing.Iterable[int]) -> Partition:  #139 (line in Coconut source)
    _coconut_where_found_0 = sorted(beads, reverse=True)  #143 (line in Coconut source)


    return _coconut_tail_call_of(Partition)(tuple(_coconut.filter(None, (  #140 (line in Coconut source)
        bead - len(_coconut_where_found_0) + i for i, bead in enumerate(_coconut_where_found_0, start=1)))))  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_beads)  #139 (line in Coconut source)


def innerRibbons(p: Partition) -> T.List[Ribbon]:  #146 (line in Coconut source)
    """
    innerRibbons :: Partition -> [Ribbon]
    -- all of those that can be taken off a partition
    """  #150 (line in Coconut source)
    return [  #151 (line in Coconut source)
        ribbon  #152 (line in Coconut source)
        for length in range(1, partitionHeight(p) + partitionWidth(p))  #153 (line in Coconut source)
        for ribbon in innerRibbonsOfLength(p, length)]  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerRibbons)  #146 (line in Coconut source)


def innerRibbonsOfLength(p: Partition, length: int) -> T.List[Ribbon]:  #158 (line in Coconut source)
    """
    innerRibbonsOfLength :: Partition -> Int -> [Ribbon]
    """  #161 (line in Coconut source)
    _coconut_where_beads_0 = _beads(p, partitionWidth(p))  #167 (line in Coconut source)


    return [  #162 (line in Coconut source)
        _measured(mkSkewPartition((p, _from_beads({*_coconut_where_beads_0} - {bead} | {bead - length}))))  #163 (line in Coconut source)
        for bead in  #164 (line in Coconut source)
        _coconut_where_beads_0 if bead >= length and bead - length not in  #165 (line in Coconut source)
        _coconut_where_beads_0] if length > 0 else []  #166 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerRibbonsOfLength)  #158 (line in Coconut source)


def outerRibbonsOfLength(p: Partition, length: int) -> T.List[Ribbon]:  #170 (line in Coconut source)
    """
    outerRibbonsOfLength :: Partition -> Int -> [Ribbon]
    -- those that can be put onto a partition
    """  #174 (line in Coconut source)
    # (it can have up to its length of rows below the partition's)
    _coconut_where_beads_1 = _beads(p, partitionWidth(p) + max(length, 0))  #181 (line in Coconut source)


    return [  #175 (line in Coconut source)
        _measured(mkSkewPartition((_from_beads({*_coconut_where_beads_1} - {bead} | {bead + length}), p)))  #176 (line in Coconut source)
        for bead in  #177 (line in Coconut source)
        _coconut_where_beads_1 if bead + length not in  #178 (line in Coconut source)
        _coconut_where_beads_1] if length > 0 else []  #179 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerRibbonsOfLength)  #170 (line in Coconut source)


def listHooks(n: int) -> T.List[Partition]:  #184 (line in Coconut source)
    """
    listHooks :: Int -> [Partition]
    -- those of n whose parts are all 1, except for the first one
    """  #188 (line in Coconut source)
    return [Partition((k,) + (1,) * (n - k)) for k in range(1, n + 1)]  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listHooks)  #184 (line in Coconut source)


__all__ = [  #192 (line in Coconut source)
    "outerCornerBoxes",  #193 (line in Coconut source)
    "outerCorners",  #194 (line in Coconut source)
    "innerCornerBoxes",  #195 (line in Coconut source)
    "extendedInnerCorners",  #196 (line in Coconut source)
    "extendedCornerSequence",  #197 (line in Coconut source)
    "cornerBoxSequence",  #198 (line in Coconut source)
    "Ribbon",  #199 (line in Coconut source)
    "isRibbon",  #200 (line in Coconut source)
    "toRibbon",  #201 (line in Coconut source)
    "innerRibbons",  #202 (line in Coconut source)
    "innerRibbonsOfLength",  #203 (line in Coconut source)
    "outerRibbonsOfLength",  #204 (line in Coconut source)
    "listHooks"]  #205 (line in Coconut source)
