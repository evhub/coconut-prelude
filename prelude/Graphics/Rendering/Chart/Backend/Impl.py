#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb6292f86

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Backend/Impl.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Backend.Impl (the Chart package): programs that draw
charts, whose instructions a backend interprets.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Control.Monad.Operational import Program  #10 (line in Coconut source)
from prelude.Control.Monad.Operational import singleton  #10 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import AlignmentFns  #11 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FillStyle  #11 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontStyle  #11 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #11 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import TextSize  #11 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Matrix  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Path  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #18 (line in Coconut source)


class _coconut_union_ChartBackendInstr(_coconut.union_base):  #21 (line in Coconut source)
    """
    data ChartBackendInstr a where
        StrokePath     :: Path -> ChartBackendInstr ()
        FillPath       :: Path -> ChartBackendInstr ()
        GetTextSize    :: String -> ChartBackendInstr TextSize
        DrawText       :: Point -> String -> ChartBackendInstr ()
        GetAlignments  :: ChartBackendInstr AlignmentFns
        WithTransform  :: Matrix -> Program ChartBackendInstr a -> ChartBackendInstr a
        WithFontStyle  :: FontStyle -> Program ChartBackendInstr a -> ChartBackendInstr a
        WithFillStyle  :: FillStyle -> Program ChartBackendInstr a -> ChartBackendInstr a
        WithLineStyle  :: LineStyle -> Program ChartBackendInstr a -> ChartBackendInstr a
        WithClipRegion :: Rect -> Program ChartBackendInstr a -> ChartBackendInstr a
    """  #34 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[StrokePath], _coconut.typing.Type[FillPath], _coconut.typing.Type[GetTextSize], _coconut.typing.Type[DrawText], _coconut.typing.Type[GetAlignments], _coconut.typing.Type[WithTransform], _coconut.typing.Type[WithFontStyle], _coconut.typing.Type[WithFillStyle], _coconut.typing.Type[WithLineStyle], _coconut.typing.Type[WithClipRegion]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ChartBackendInstr]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('StrokePath', 'FillPath', 'GetTextSize', 'DrawText', 'GetAlignments', 'WithTransform', 'WithFontStyle', 'WithFillStyle', 'WithLineStyle', 'WithClipRegion')  #21 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ChartBackendInstr = _coconut.class_named(_coconut_py_str('ChartBackendInstr'))(_coconut_union_ChartBackendInstr)  #21 (line in Coconut source)
class StrokePath(_coconut_union_ChartBackendInstr, _coconut.NamedTuple("StrokePath", [("path", 'Path')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('path',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        path: Path  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #35 (line in Coconut source)
class FillPath(_coconut_union_ChartBackendInstr, _coconut.NamedTuple("FillPath", [("path", 'Path')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('path',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        path: Path  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #36 (line in Coconut source)
class GetTextSize(_coconut_union_ChartBackendInstr, _coconut.NamedTuple("GetTextSize", [("text", 'str')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('text',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        text: str  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #37 (line in Coconut source)
class DrawText(_coconut_union_ChartBackendInstr, _coconut.NamedTuple("DrawText", [("point", 'Point'), ("text", 'str')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('point', 'text')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        point: Point  #38 (line in Coconut source)
        text: str  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (point, text,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('point', 'text'))  #38 (line in Coconut source)
class GetAlignments(_coconut_union_ChartBackendInstr, _coconut.collections.namedtuple("GetAlignments", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class WithTransform(_coconut_union_ChartBackendInstr, _coconut.NamedTuple("WithTransform", [("matrix", 'Matrix'), ("program", 'T.Any')]), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('matrix', 'program')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        matrix: Matrix  #40 (line in Coconut source)
        program: T.Any  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matrix, program,) = _coconut.data_field_getters(2)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matrix', 'program'))  #40 (line in Coconut source)
class WithFontStyle(_coconut_union_ChartBackendInstr, _coconut.NamedTuple("WithFontStyle", [("font_style", 'FontStyle'), ("program", 'T.Any')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('font_style', 'program')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        font_style: FontStyle  #41 (line in Coconut source)
        program: T.Any  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (font_style, program,) = _coconut.data_field_getters(2)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('font_style', 'program'))  #41 (line in Coconut source)
class WithFillStyle(_coconut_union_ChartBackendInstr, _coconut.NamedTuple("WithFillStyle", [("fill_style", 'FillStyle'), ("program", 'T.Any')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('fill_style', 'program')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        fill_style: FillStyle  #42 (line in Coconut source)
        program: T.Any  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fill_style, program,) = _coconut.data_field_getters(2)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fill_style', 'program'))  #42 (line in Coconut source)
class WithLineStyle(_coconut_union_ChartBackendInstr, _coconut.NamedTuple("WithLineStyle", [("line_style", 'LineStyle'), ("program", 'T.Any')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('line_style', 'program')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        line_style: LineStyle  #43 (line in Coconut source)
        program: T.Any  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line_style, program,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line_style', 'program'))  #43 (line in Coconut source)
class WithClipRegion(_coconut_union_ChartBackendInstr, _coconut.NamedTuple("WithClipRegion", [("rect", 'Rect'), ("program", 'T.Any')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('rect', 'program')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        rect: Rect  #44 (line in Coconut source)
        program: T.Any  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rect, program,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rect', 'program'))  #44 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    ChartBackendInstr = StrokePath | FillPath | GetTextSize | DrawText | GetAlignments | WithTransform | WithFontStyle | WithFillStyle | WithLineStyle | WithClipRegion  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_ChartBackendInstr.__union_variants__ = (StrokePath, FillPath, GetTextSize, DrawText, GetAlignments, WithTransform, WithFontStyle, WithFillStyle, WithLineStyle, WithClipRegion)  #21 (line in Coconut source)
    _coconut_union_ChartBackendInstr.__union__ = _coconut_union_ChartBackendInstr  #21 (line in Coconut source)
    ChartBackendInstr = _coconut_union_ChartBackendInstr  #21 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #47 (line in Coconut source)
if TYPE_CHECKING:  #47 (line in Coconut source)
    BackendProgram = _coconut.TypeAliasType("BackendProgram", 'Program[ChartBackendInstr, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    BackendProgram = _coconut_type_alias('BackendProgram', 'Program[ChartBackendInstr, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #47 (line in Coconut source)



@_coconut_tco  #50 (line in Coconut source)
def strokePath(path: Path) -> BackendProgram[Unit]:  #50 (line in Coconut source)
    """
    strokePath :: Path -> BackendProgram ()
    -- draws lines along a path
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(StrokePath(path))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strokePath)  #50 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def fillPath(path: Path) -> BackendProgram[Unit]:  #58 (line in Coconut source)
    """
    fillPath :: Path -> BackendProgram ()
    -- fills the inside of a path
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(FillPath(path))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillPath)  #58 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def textSize(text: str) -> BackendProgram[TextSize]:  #66 (line in Coconut source)
    """
    textSize :: String -> BackendProgram TextSize
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(GetTextSize(text))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textSize)  #66 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def drawText(p: Point, text: str) -> BackendProgram[Unit]:  #73 (line in Coconut source)
    """
    drawText :: Point -> String -> BackendProgram ()
    -- draws text whose baseline starts at a point
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(DrawText(p, text))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawText)  #73 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def withTransform(matrix: Matrix, program: BackendProgram[_coconut_typevar_A_1]) -> BackendProgram[_coconut_typevar_A_1]:  #81 (line in Coconut source)
    """
    withTransform :: Matrix -> BackendProgram a -> BackendProgram a
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(WithTransform(matrix, program))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTransform)  #81 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def withFontStyle(style: FontStyle, program: BackendProgram[_coconut_typevar_A_2]) -> BackendProgram[_coconut_typevar_A_2]:  #88 (line in Coconut source)
    """
    withFontStyle :: FontStyle -> BackendProgram a -> BackendProgram a
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(WithFontStyle(style, program))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFontStyle)  #88 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def withFillStyle(style: FillStyle, program: BackendProgram[_coconut_typevar_A_3]) -> BackendProgram[_coconut_typevar_A_3]:  #95 (line in Coconut source)
    """
    withFillStyle :: FillStyle -> BackendProgram a -> BackendProgram a
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(WithFillStyle(style, program))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFillStyle)  #95 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def withLineStyle(style: LineStyle, program: BackendProgram[_coconut_typevar_A_4]) -> BackendProgram[_coconut_typevar_A_4]:  #102 (line in Coconut source)
    """
    withLineStyle :: LineStyle -> BackendProgram a -> BackendProgram a
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(WithLineStyle(style, program))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLineStyle)  #102 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def withClipRegion(rect: Rect, program: BackendProgram[_coconut_typevar_A_5]) -> BackendProgram[_coconut_typevar_A_5]:  #109 (line in Coconut source)
    """
    withClipRegion :: Rect -> BackendProgram a -> BackendProgram a
    -- draws only what's inside of a rectangle
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(WithClipRegion(rect, program))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withClipRegion)  #109 (line in Coconut source)


_alignments: BackendProgram[AlignmentFns] = singleton(GetAlignments())  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)

#: getPointAlignFn :: BackendProgram (Point -> Point)
getPointAlignFn: BackendProgram[_coconut.typing.Callable[[Point], Point]] = fmap(((lambda _coconut_obj: _coconut_obj.afPointAlignFn) if TYPE_CHECKING else _coconut.operator.attrgetter("afPointAlignFn")), _alignments)  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)

#: getCoordAlignFn :: BackendProgram (Point -> Point)
getCoordAlignFn: BackendProgram[_coconut.typing.Callable[[Point], Point]] = fmap(((lambda _coconut_obj: _coconut_obj.afCoordAlignFn) if TYPE_CHECKING else _coconut.operator.attrgetter("afCoordAlignFn")), _alignments)  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


__all__ = [  #126 (line in Coconut source)
    "ChartBackendInstr",  #127 (line in Coconut source)
    "StrokePath",  #128 (line in Coconut source)
    "FillPath",  #129 (line in Coconut source)
    "GetTextSize",  #130 (line in Coconut source)
    "DrawText",  #131 (line in Coconut source)
    "GetAlignments",  #132 (line in Coconut source)
    "WithTransform",  #133 (line in Coconut source)
    "WithFontStyle",  #134 (line in Coconut source)
    "WithFillStyle",  #135 (line in Coconut source)
    "WithLineStyle",  #136 (line in Coconut source)
    "WithClipRegion",  #137 (line in Coconut source)
    "BackendProgram",  #138 (line in Coconut source)
    "strokePath",  #139 (line in Coconut source)
    "fillPath",  #140 (line in Coconut source)
    "textSize",  #141 (line in Coconut source)
    "drawText",  #142 (line in Coconut source)
    "withTransform",  #143 (line in Coconut source)
    "withFontStyle",  #144 (line in Coconut source)
    "withFillStyle",  #145 (line in Coconut source)
    "withLineStyle",  #146 (line in Coconut source)
    "withClipRegion",  #147 (line in Coconut source)
    "getPointAlignFn",  #148 (line in Coconut source)
    "getCoordAlignFn"]  #149 (line in Coconut source)
