#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa25c8880

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Granite/Figure.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Figure: charts beside and above each other.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



from itertools import accumulate  #5 (line in Coconut source)
import math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Granite.Render.Pipeline import chartToScene  #9 (line in Coconut source)
from prelude.Granite.Render.Scene import MTranslate  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import Scene  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import pxPerChar  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import pxPerLine  #10 (line in Coconut source)
import prelude.Granite.Render.Svg as _Svg  #11 (line in Coconut source)
import prelude.Granite.Render.Terminal as _Terminal  #12 (line in Coconut source)
from prelude.Granite.Spec import Chart  #13 (line in Coconut source)
from prelude.Granite.Spec import SizeResponsive  #13 (line in Coconut source)


class _coconut_union_Figure(_coconut.union_base):  #16 (line in Coconut source)
    """
    data Figure = Single Chart | Beside [Figure] | Above [Figure]
    """  #19 (line in Coconut source)

    __slots__ = ()  #16 (line in Coconut source)
    if TYPE_CHECKING:  #16 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Single], _coconut.typing.Type[Beside], _coconut.typing.Type[Above]], ...]]'  #16 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Figure]]'  #16 (line in Coconut source)
    else:  #16 (line in Coconut source)
        _coconut_union_variants = ('Single', 'Beside', 'Above')  #16 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Figure = _coconut.class_named(_coconut_py_str('Figure'))(_coconut_union_Figure)  #16 (line in Coconut source)
class Single(_coconut_union_Figure, _coconut.NamedTuple("Single", [("chart", 'Chart')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('chart',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        chart: Chart  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chart,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chart',))  #21 (line in Coconut source)
class Beside(_coconut_union_Figure, _coconut.NamedTuple("Beside", [("figures", '_coconut.typing.Sequence[Figure]')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('figures',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        figures: _coconut.typing.Sequence[Figure]  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (figures,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('figures',))  #22 (line in Coconut source)
class Above(_coconut_union_Figure, _coconut.NamedTuple("Above", [("figures", '_coconut.typing.Sequence[Figure]')]), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('figures',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        figures: _coconut.typing.Sequence[Figure]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (figures,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('figures',))  #23 (line in Coconut source)


if TYPE_CHECKING:  #16 (line in Coconut source)
    Figure: _coconut.typing.TypeAlias = Single | Beside | Above  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_union_Figure.__union_variants__ = (Single, Beside, Above)  #16 (line in Coconut source)
    _coconut_union_Figure.__union__ = _coconut_union_Figure  #16 (line in Coconut source)
    Figure = _coconut_union_Figure  #16 (line in Coconut source)

def single(chart: Chart) -> Figure:  #26 (line in Coconut source)
    """
    single :: Chart -> Figure
    """  #29 (line in Coconut source)
    return Single(chart)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #26 (line in Coconut source)


def hconcat(figures: _coconut.typing.Sequence[Figure]) -> Figure:  #33 (line in Coconut source)
    """
    hconcat :: [Figure] -> Figure
    """  #36 (line in Coconut source)
    return (  #37 (line in Coconut source)
        figures[0]  #38 (line in Coconut source)
        if len(figures) == 1  #39 (line in Coconut source)
        else Beside(  #40 (line in Coconut source)
            [g for f in figures for g in (f.figures if (_coconut.isinstance)(f, Beside) else [f,])]))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hconcat)  #33 (line in Coconut source)


def vconcat(figures: _coconut.typing.Sequence[Figure]) -> Figure:  #46 (line in Coconut source)
    """
    vconcat :: [Figure] -> Figure
    """  #49 (line in Coconut source)
    return (  #50 (line in Coconut source)
        figures[0]  #51 (line in Coconut source)
        if len(figures) == 1  #52 (line in Coconut source)
        else Above(  #53 (line in Coconut source)
            [g for f in figures for g in (f.figures if (_coconut.isinstance)(f, Above) else [f,])]))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vconcat)  #46 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def beside(a: Figure, b: Figure) -> Figure:  #59 (line in Coconut source)
    """
    beside :: Figure -> Figure -> Figure
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(hconcat)([a, b])  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beside)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def above(a: Figure, b: Figure) -> Figure:  #66 (line in Coconut source)
    """
    above :: Figure -> Figure -> Figure
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(vconcat)([a, b])  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(above)  #66 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def figureToScene(figure: Figure) -> Scene:  #73 (line in Coconut source)
        """
    figureToScene :: Figure -> Scene
    """  #73 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #73 (line in Coconut source)
            if _coconut.isinstance(figure, Single) or _coconut.isinstance(figure, Beside) or _coconut.isinstance(figure, Above):  #73 (line in Coconut source)
                pass  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(figure)  #73 (line in Coconut source)
        if _coconut.isinstance(figure, Single):  #78 (line in Coconut source)
            chart = figure.chart  #78 (line in Coconut source)
            return chartToScene(chart)  #78 (line in Coconut source)
        if _coconut.isinstance(figure, Beside):  #79 (line in Coconut source)
            _coconut_case_figures_0 = figure.figures  #79 (line in Coconut source)
            _coconut_where_scenes_0 = list(map(figureToScene, _coconut_case_figures_0))  #85 (line in Coconut source)
            _coconut_where_starts_0, _coconut_where_width_0 = _along(  #86 (line in Coconut source)
                pxPerChar, 2 * pxPerChar, [s.sceneWidth for s in _coconut_where_scenes_0])  #87 (line in Coconut source)
            return Scene(  #80 (line in Coconut source)
                _coconut_where_width_0,  #81 (line in Coconut source)
                max((s.sceneHeight for s in _coconut_where_scenes_0), default=0),  #82 (line in Coconut source)
                [MTranslate(x, 0, s.sceneMarks) for x, s in zip(_coconut_where_starts_0, _coconut_where_scenes_0)])  #83 (line in Coconut source)

        if _coconut.isinstance(figure, Above):  #89 (line in Coconut source)
            _coconut_case_figures_1 = figure.figures  #89 (line in Coconut source)
            _coconut_where_scenes_1 = list(map(figureToScene, _coconut_case_figures_1))  #95 (line in Coconut source)
            _coconut_where_starts_1, _coconut_where_height_0 = _along(  #96 (line in Coconut source)
                pxPerLine, pxPerLine, [s.sceneHeight for s in _coconut_where_scenes_1])  #97 (line in Coconut source)


            return Scene(  #90 (line in Coconut source)
                max((s.sceneWidth for s in _coconut_where_scenes_1), default=0),  #91 (line in Coconut source)
                _coconut_where_height_0,  #92 (line in Coconut source)
                [MTranslate(0, y, s.sceneMarks) for y, s in zip(_coconut_where_starts_1, _coconut_where_scenes_1)])  #93 (line in Coconut source)

        raise _coconut.NotImplementedError  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    @_coconut_match_params('1 figure', {"figure": 'Figure', "return": 'Scene'})  #73 (line in Coconut source)
    def figureToScene(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """
    figureToScene :: Figure -> Scene
    """  #73 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Single):  #78 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Single and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Single, 'Single', 1)  #78 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #78 (line in Coconut source)
                        _coconut_match_set_name_chart = _coconut_match_temp_1[0]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                chart = _coconut_match_set_name_chart  #78 (line in Coconut source)

                return _coconut_tail_call_of(chartToScene)(chart)  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Beside):  #79 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Beside and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Beside, 'Beside', 1)  #79 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_figures = _coconut_match_temp_3[0]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                figures = _coconut_match_set_name_figures  #79 (line in Coconut source)

                _coconut_where_scenes_0 = list(map(figureToScene, figures))  #85 (line in Coconut source)
                _coconut_where_starts_0, _coconut_where_width_0 = _along(  #86 (line in Coconut source)
                    pxPerChar, 2 * pxPerChar, [s.sceneWidth for s in _coconut_where_scenes_0])  #87 (line in Coconut source)
                return _coconut_tail_call_of(Scene)(  #80 (line in Coconut source)
                    _coconut_where_width_0,  #81 (line in Coconut source)
                    max((s.sceneHeight for s in _coconut_where_scenes_0), default=0),  #82 (line in Coconut source)
                    [MTranslate(x, 0, s.sceneMarks) for x, s in zip(_coconut_where_starts_0, _coconut_where_scenes_0)])  #83 (line in Coconut source)


        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Above):  #89 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Above and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Above, 'Above', 1)  #89 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_figures = _coconut_match_temp_5[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                figures = _coconut_match_set_name_figures  #89 (line in Coconut source)

                _coconut_where_scenes_1 = list(map(figureToScene, figures))  #95 (line in Coconut source)
                _coconut_where_starts_1, _coconut_where_height_0 = _along(  #96 (line in Coconut source)
                    pxPerLine, pxPerLine, [s.sceneHeight for s in _coconut_where_scenes_1])  #97 (line in Coconut source)


                return _coconut_tail_call_of(Scene)(  #90 (line in Coconut source)
                    max((s.sceneWidth for s in _coconut_where_scenes_1), default=0),  #91 (line in Coconut source)
                    _coconut_where_height_0,  #92 (line in Coconut source)
                    [MTranslate(0, y, s.sceneMarks) for y, s in zip(_coconut_where_starts_1, _coconut_where_scenes_1)])  #93 (line in Coconut source)


        if _coconut_match_check_0 is False:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def figureToScene', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




def _along(step: float, gap: float, lengths: _coconut.typing.Sequence[float]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[float], float]):  #101 (line in Coconut source)
    """Where each starts, in whole characters, and how long they are together."""  #102 (line in Coconut source)
    _coconut_where_starts_2 = list(  #104 (line in Coconut source)
        accumulate(  #105 (line in Coconut source)
            [0, *(step * math.ceil(length / step) + gap for length in lengths)]))  #106 (line in Coconut source)


    return (_coconut_where_starts_2, max(0, _coconut_where_starts_2[-1] - gap))  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #101 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def renderFigureSvg(figure: Figure) -> str:  #111 (line in Coconut source)
    """
    renderFigureSvg :: Figure -> Text
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(((  #115 (line in Coconut source)
        _Svg.renderSceneResponsive  #116 (line in Coconut source)
        if all(((isinstance)(c.chartSize, SizeResponsive) for c in _charts(figure)))  #117 (line in Coconut source)
        else _Svg.renderScene)))(  #118 (line in Coconut source)
        figureToScene(figure))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderFigureSvg)  #111 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def renderFigureTerminal(figure: Figure) -> str:  #122 (line in Coconut source)
    """
    renderFigureTerminal :: Figure -> Text
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(_Terminal.renderScene)(figureToScene(figure))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderFigureTerminal)  #122 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    def _charts(figure: Figure) -> T.List[Chart]:  #129 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #129 (line in Coconut source)
            if _coconut.isinstance(figure, Single) or _coconut.isinstance(figure, Beside) or _coconut.isinstance(figure, Above):  #129 (line in Coconut source)
                pass  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                _coconut.match_must_be_total(figure)  #129 (line in Coconut source)
        if _coconut.isinstance(figure, Single):  #131 (line in Coconut source)
            chart = figure.chart  #131 (line in Coconut source)
            return [chart,]  #131 (line in Coconut source)
        if _coconut.isinstance(figure, Beside):  #132 (line in Coconut source)
            _coconut_case_figures_2 = figure.figures  #132 (line in Coconut source)
            return [c for f in _coconut_case_figures_2 for c in _charts(f)]  #132 (line in Coconut source)
        if _coconut.isinstance(figure, Above):  #133 (line in Coconut source)
            _coconut_case_figures_3 = figure.figures  #133 (line in Coconut source)
            return [c for f in _coconut_case_figures_3 for c in _charts(f)]  #133 (line in Coconut source)


        raise _coconut.NotImplementedError  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_match_params('1 figure', {"figure": 'Figure', "return": 'T.List[Chart]'})  #129 (line in Coconut source)
    def _charts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        if not _coconut_match_check_1:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Single):  #131 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Single and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Single, 'Single', 1)  #131 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_chart = _coconut_match_temp_7[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_1 = True  #131 (line in Coconut source)
            if _coconut_match_check_1:  #131 (line in Coconut source)
                chart = _coconut_match_set_name_chart  #131 (line in Coconut source)

                return [chart,]  #131 (line in Coconut source)

        if not _coconut_match_check_1:  #132 (line in Coconut source)
            if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Beside):  #132 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Beside and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Beside, 'Beside', 1)  #132 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_figures = _coconut_match_temp_9[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_1 = True  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                figures = _coconut_match_set_name_figures  #132 (line in Coconut source)

                return [c for f in figures for c in _charts(f)]  #132 (line in Coconut source)

        if not _coconut_match_check_1:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Above):  #133 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Above and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, Above, 'Above', 1)  #133 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_figures = _coconut_match_temp_11[0]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_1 = True  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                figures = _coconut_match_set_name_figures  #133 (line in Coconut source)

                return [c for f in figures for c in _charts(f)]  #133 (line in Coconut source)



        if _coconut_match_check_1 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _charts', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




__all__ = [  #136 (line in Coconut source)
    "above",  #137 (line in Coconut source)
    "Above",  #138 (line in Coconut source)
    "Beside",  #139 (line in Coconut source)
    "beside",  #140 (line in Coconut source)
    "Figure",  #141 (line in Coconut source)
    "figureToScene",  #142 (line in Coconut source)
    "hconcat",  #143 (line in Coconut source)
    "renderFigureSvg",  #144 (line in Coconut source)
    "renderFigureTerminal",  #145 (line in Coconut source)
    "single",  #146 (line in Coconut source)
    "Single",  #147 (line in Coconut source)
    "vconcat"]  #148 (line in Coconut source)
