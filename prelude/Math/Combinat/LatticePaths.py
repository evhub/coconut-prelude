#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5f86c179

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Math/Combinat/LatticePaths.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.LatticePaths: paths that go up or down by one with every step
to the right. Dyck paths never go below where they start, and end where they started.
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

from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.deriving import Read  #8 (line in Coconut source)
from prelude.Math.Combinat.ASCII import ASCII  #9 (line in Coconut source)
from prelude.Math.Combinat.ASCII import asciiFromLines  #9 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Sequences import binomial  #10 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Sequences import catalan  #10 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Sequences import catalanTriangle  #10 (line in Coconut source)
from prelude.Math.Combinat.Trees.Binary import LeftParen  #11 (line in Coconut source)
from prelude.Math.Combinat.Trees.Binary import nestedParentheses  #11 (line in Coconut source)
from prelude.Math.Combinat.Trees.Binary import Parens  #11 (line in Coconut source)
from prelude.Math.Combinat.Trees.Binary import randomNestedParentheses  #11 (line in Coconut source)
from prelude.Math.Combinat.Trees.Binary import RightParen  #11 (line in Coconut source)


@deriving(Ord, Read)  #16 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Step'))  #17 (line in Coconut source)
class _coconut_union_Step(_coconut.union_base):  #17 (line in Coconut source)
    """
    data Step = UpStep | DownStep
    """  #20 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UpStep], _coconut.typing.Type[DownStep]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Step]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('UpStep', 'DownStep')  #17 (line in Coconut source)
class UpStep(_coconut_union_Step, _coconut.collections.namedtuple("UpStep", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

class DownStep(_coconut_union_Step, _coconut.collections.namedtuple("DownStep", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)



if TYPE_CHECKING:  #17 (line in Coconut source)
    Step: _coconut.typing.TypeAlias = UpStep | DownStep  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_Step.__union_variants__ = (UpStep, DownStep)  #17 (line in Coconut source)
    _coconut_union_Step.__union__ = _coconut_union_Step  #17 (line in Coconut source)
    Step = _coconut_union_Step  #17 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    LatticePath = _coconut.TypeAliasType("LatticePath", 'T.Tuple[Step, ...]')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    LatticePath = _coconut_type_alias('LatticePath', 'T.Tuple[Step, ...]', _coconut.globals())  #25 (line in Coconut source)



def _heights(path: LatticePath) -> T.List[int]:  #28 (line in Coconut source)
    """How high a path is at the start and after each step."""  #29 (line in Coconut source)
    return (  #30 (line in Coconut source)
        (list)(  #34 (line in Coconut source)
        (scan)((_coconut.operator.add),  #33 (line in Coconut source)
        (map)(lambda step: 1 if (_coconut.isinstance)(step, UpStep) else -1, path)  #32 (line in Coconut source)
        , 0)))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_heights)  #28 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def asciiPath(path: LatticePath) -> ASCII:  #38 (line in Coconut source)
    """
    asciiPath :: LatticePath -> ASCII
    -- a picture of a path that never goes below where it starts
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(asciiFromLines)(  #43 (line in Coconut source)
        ("".join(  #44 (line in Coconut source)
            [("/" if after > before else "\\") if min(before, after) == row else " "  #45 (line in Coconut source)
            for before, after in windowsof(2, _heights(path))])  #46 (line in Coconut source)
        for row in range(pathHeight(path) - 1, -1, -1)))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiPath)  #38 (line in Coconut source)


def isValidPath(path: LatticePath) -> bool:  #52 (line in Coconut source)
    """
    isValidPath :: LatticePath -> Bool
    -- whether it never goes below where it starts
    """  #56 (line in Coconut source)
    return min(_heights(path)) == 0  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValidPath)  #52 (line in Coconut source)


def isDyckPath(path: LatticePath) -> bool:  #60 (line in Coconut source)
    """
    isDyckPath :: LatticePath -> Bool
    """  #63 (line in Coconut source)
    return isValidPath(path) and pathEndpoint(path)[1] == 0  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDyckPath)  #60 (line in Coconut source)


def pathHeight(path: LatticePath) -> int:  #67 (line in Coconut source)
    """
    pathHeight :: LatticePath -> Int
    """  #70 (line in Coconut source)
    return max(_heights(path))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathHeight)  #67 (line in Coconut source)


def pathEndpoint(path: LatticePath) -> (_coconut.typing.Tuple[int, int]):  #74 (line in Coconut source)
    """
    pathEndpoint :: LatticePath -> (Int, Int)
    """  #77 (line in Coconut source)
    return (len(path), _heights(path)[-1])  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathEndpoint)  #74 (line in Coconut source)


def pathCoordinates(path: LatticePath) -> T.List[(_coconut.typing.Tuple[int, int])]:  #81 (line in Coconut source)
    """
    pathCoordinates :: LatticePath -> [(Int, Int)]
    -- of the points after the first, which is (0, 0)
    """  #85 (line in Coconut source)
    return list(enumerate(_heights(path)))[1:]  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathCoordinates)  #81 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def pathNumberOfUpSteps(path: LatticePath) -> int:  #89 (line in Coconut source)
    """
    pathNumberOfUpSteps :: LatticePath -> Int
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(path.count)(UpStep())  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathNumberOfUpSteps)  #89 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def pathNumberOfDownSteps(path: LatticePath) -> int:  #96 (line in Coconut source)
    """
    pathNumberOfDownSteps :: LatticePath -> Int
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(path.count)(DownStep())  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathNumberOfDownSteps)  #96 (line in Coconut source)


def pathNumberOfUpDownSteps(path: LatticePath) -> (_coconut.typing.Tuple[int, int]):  #103 (line in Coconut source)
    """
    pathNumberOfUpDownSteps :: LatticePath -> (Int, Int)
    """  #106 (line in Coconut source)
    return (pathNumberOfUpSteps(path), pathNumberOfDownSteps(path))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathNumberOfUpDownSteps)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def pathNumberOfPeaks(path: LatticePath) -> int:  #110 (line in Coconut source)
    """
    pathNumberOfPeaks :: LatticePath -> Int
    -- how often a step up is followed by one down
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(list(windowsof(2, path)).count)((UpStep(), DownStep()))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathNumberOfPeaks)  #110 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def pathNumberOfZeroTouches(path: LatticePath) -> int:  #118 (line in Coconut source)
    """
    pathNumberOfZeroTouches :: LatticePath -> Int
    -- how often it's back at the height where it started
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(pathNumberOfTouches_)(0, path)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathNumberOfZeroTouches)  #118 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def pathNumberOfTouches_(height: int, path: LatticePath) -> int:  #126 (line in Coconut source)
    """
    pathNumberOfTouches' :: Int -> LatticePath -> Int
    -- how often it gets to a height
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(_heights(path)[1:].count)(height)  #131 (line in Coconut source)


# Dyck paths:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathNumberOfTouches_)  #126 (line in Coconut source)


def dyckPaths(half: int) -> T.List[LatticePath]:  #137 (line in Coconut source)
    """
    dyckPaths :: Int -> [LatticePath]
    -- all of those with this many steps up (and as many down)
    """  #141 (line in Coconut source)
    return (  #142 (line in Coconut source)
        (list)(  #146 (line in Coconut source)
        (map)(nestedParensToDyckPath,  #145 (line in Coconut source)
        (nestedParentheses)(half))))  #144 (line in Coconut source)


# countDyckPaths :: Int -> Integer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dyckPaths)  #137 (line in Coconut source)


countDyckPaths = catalan  #151 (line in Coconut source)


def nestedParensToDyckPath(parens: Parens) -> LatticePath:  #154 (line in Coconut source)
    """
    nestedParensToDyckPath :: [Paren] -> LatticePath
    """  #157 (line in Coconut source)
    return tuple((UpStep() if (isinstance)(paren, LeftParen) else DownStep() for paren in parens))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nestedParensToDyckPath)  #154 (line in Coconut source)


def dyckPathToNestedParens(path: LatticePath) -> Parens:  #161 (line in Coconut source)
    """
    dyckPathToNestedParens :: LatticePath -> [Paren]
    """  #164 (line in Coconut source)
    return tuple((LeftParen() if (_coconut.isinstance)(step, UpStep) else RightParen() for step in path))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dyckPathToNestedParens)  #161 (line in Coconut source)


def _bracket(path: LatticePath) -> LatticePath:  #168 (line in Coconut source)
    return (UpStep(), *path, DownStep())  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracket)  #168 (line in Coconut source)


def boundedDyckPaths(most: int, half: int) -> T.List[LatticePath]:  #171 (line in Coconut source)
    """
    boundedDyckPaths :: Int -> Int -> [LatticePath]
    -- those up to a height, with this many steps up
    """  #175 (line in Coconut source)
    return [(),] if half == 0 and most >= 0 else [] if half < 0 or most <= 0 else [  #176 (line in Coconut source)
        _bracket(first) + rest  #177 (line in Coconut source)
        for size in (half, *range(1, half))  #178 (line in Coconut source)
        for first in boundedDyckPaths(most - 1, size - 1)  #179 (line in Coconut source)
        for rest in boundedDyckPaths(most, half - size)]  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundedDyckPaths)  #171 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def latticePaths(end: (_coconut.typing.Tuple[int, int])) -> T.List[LatticePath]:  #184 (line in Coconut source)
    """
    latticePaths :: (Int, Int) -> [LatticePath]
    -- those from (0, 0) to a point that never go below 0
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(_paths_to)(*end)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(latticePaths)  #184 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def _paths_to(x: int, y: int) -> T.List[LatticePath]:  #192 (line in Coconut source)
    if x < 0 or y < 0 or (x - y) % 2:  #193 (line in Coconut source)
        return []  #193 (line in Coconut source)
    if y == 0:  #193 (line in Coconut source)
        return _coconut_tail_call_of(dyckPaths)(x // 2)  #193 (line in Coconut source)
    return [*((UpStep(), *rest) for rest in _paths_to(x - 1, y - 1)), *(  #194 (line in Coconut source)
            _bracket(first) + rest  #196 (line in Coconut source)
            for size in range(1, x // 2 + 1)  #197 (line in Coconut source)
            for first in dyckPaths(size - 1)  #198 (line in Coconut source)
            for rest in _paths_to(x - 2 * size, y))]  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paths_to)  #192 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def countLatticePaths(end: (_coconut.typing.Tuple[int, int])) -> int:  #204 (line in Coconut source)
    """
    countLatticePaths :: (Int, Int) -> Integer
    """  #207 (line in Coconut source)
    x, y = end  #208 (line in Coconut source)
    if (x + y) % 2 or y < 0:  #209 (line in Coconut source)
        return 0  #209 (line in Coconut source)
    return _coconut_tail_call_of(catalanTriangle)((x + y) // 2, (x - y) // 2)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countLatticePaths)  #204 (line in Coconut source)


def touchingDyckPaths(touches: int, half: int) -> T.List[LatticePath]:  #212 (line in Coconut source)
    """
    touchingDyckPaths :: Int -> Int -> [LatticePath]
    -- those that are back at 0 this often, with this many steps up
    """  #216 (line in Coconut source)
    return [(),] if touches == half == 0 else [] if touches <= 0 or half <= 0 else [  #217 (line in Coconut source)
        _bracket(first) + rest  #218 (line in Coconut source)
        for size in range(1, half + 1)  #219 (line in Coconut source)
        for first in dyckPaths(size - 1)  #220 (line in Coconut source)
        for rest in touchingDyckPaths(touches - 1, half - size)]  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(touchingDyckPaths)  #212 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def countTouchingDyckPaths(touches: int, half: int) -> int:  #225 (line in Coconut source)
    """
    countTouchingDyckPaths :: Int -> Int -> Integer
    """  #228 (line in Coconut source)
    if touches == half == 0:  #231 (line in Coconut source)
        return 1  #231 (line in Coconut source)
    return _coconut_tail_call_of(countLatticePaths)((2 * half - touches - 1, touches - 1))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countTouchingDyckPaths)  #225 (line in Coconut source)


def peakingDyckPaths(peaks: int, half: int) -> T.List[LatticePath]:  #236 (line in Coconut source)
    """
    peakingDyckPaths :: Int -> Int -> [LatticePath]
    -- those with this many peaks, and this many steps up
    """  #240 (line in Coconut source)
    return [(),] if peaks == half == 0 else [] if peaks <= 0 or half <= 0 else [  #241 (line in Coconut source)
        _bracket(first) + rest  #242 (line in Coconut source)
        for size in range(1, half + 1)  #243 (line in Coconut source)
        for inside in ((0,) if size == 1 else range(1, peaks + 1))  #244 (line in Coconut source)
        for first in peakingDyckPaths(inside, size - 1)  #245 (line in Coconut source)
        for rest in peakingDyckPaths(peaks - max(inside, 1), half - size)]  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peakingDyckPaths)  #236 (line in Coconut source)


def countPeakingDyckPaths(peaks: int, half: int) -> int:  #250 (line in Coconut source)
    """
    countPeakingDyckPaths :: Int -> Int -> Integer
    -- which are the Narayana numbers
    """  #254 (line in Coconut source)
    return 1 if peaks == half == 0 else 0 if peaks <= 0 or half <= 0 else (  #255 (line in Coconut source)
        binomial(half, peaks) * binomial(half, peaks - 1) // half)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countPeakingDyckPaths)  #250 (line in Coconut source)


def randomDyckPath(half: int, g: T.Any) -> (_coconut.typing.Tuple[LatticePath, T.Any]):  #260 (line in Coconut source)
    """
    randomDyckPath :: RandomGen g => Int -> g -> (LatticePath, g)
    """  #263 (line in Coconut source)
    _coconut_where_parens_0, _coconut_where_rest_0 = randomNestedParentheses(half, g)  #265 (line in Coconut source)


    return (nestedParensToDyckPath(_coconut_where_parens_0), _coconut_where_rest_0)  #264 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomDyckPath)  #260 (line in Coconut source)


__all__ = [  #268 (line in Coconut source)
    "Step",  #269 (line in Coconut source)
    "UpStep",  #270 (line in Coconut source)
    "DownStep",  #271 (line in Coconut source)
    "LatticePath",  #272 (line in Coconut source)
    "asciiPath",  #273 (line in Coconut source)
    "isValidPath",  #274 (line in Coconut source)
    "isDyckPath",  #275 (line in Coconut source)
    "pathHeight",  #276 (line in Coconut source)
    "pathEndpoint",  #277 (line in Coconut source)
    "pathCoordinates",  #278 (line in Coconut source)
    "pathNumberOfUpSteps",  #279 (line in Coconut source)
    "pathNumberOfDownSteps",  #280 (line in Coconut source)
    "pathNumberOfUpDownSteps",  #281 (line in Coconut source)
    "pathNumberOfPeaks",  #282 (line in Coconut source)
    "pathNumberOfZeroTouches",  #283 (line in Coconut source)
    "pathNumberOfTouches_",  #284 (line in Coconut source)
    "dyckPaths",  #285 (line in Coconut source)
    "countDyckPaths",  #286 (line in Coconut source)
    "nestedParensToDyckPath",  #287 (line in Coconut source)
    "dyckPathToNestedParens",  #288 (line in Coconut source)
    "boundedDyckPaths",  #289 (line in Coconut source)
    "latticePaths",  #290 (line in Coconut source)
    "countLatticePaths",  #291 (line in Coconut source)
    "touchingDyckPaths",  #292 (line in Coconut source)
    "countTouchingDyckPaths",  #293 (line in Coconut source)
    "peakingDyckPaths",  #294 (line in Coconut source)
    "countPeakingDyckPaths",  #295 (line in Coconut source)
    "randomDyckPath"]  #296 (line in Coconut source)
