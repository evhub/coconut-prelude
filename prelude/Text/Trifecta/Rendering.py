#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2fdec3bc

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Trifecta/Rendering.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Trifecta.Rendering: lines of a text, with carets, spans, and fixes drawn
below what they're about.

    1 | 1 + x * 2
      |     ^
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.Prettyprinter import AvailablePerLine  #11 (line in Coconut source)
from prelude.Prettyprinter import Doc  #11 (line in Coconut source)
from prelude.Prettyprinter import align  #11 (line in Coconut source)
from prelude.Prettyprinter import annotate  #11 (line in Coconut source)
from prelude.Prettyprinter import fill  #11 (line in Coconut source)
from prelude.Prettyprinter import hcat  #11 (line in Coconut source)
from prelude.Prettyprinter import nesting  #11 (line in Coconut source)
from prelude.Prettyprinter import pageWidth  #11 (line in Coconut source)
from prelude.Prettyprinter import pretty  #11 (line in Coconut source)
from prelude.Prettyprinter import vsep  #11 (line in Coconut source)
from prelude.Prettyprinter import _coconut_op_U3c_U2b_U3e  #11 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Blue  #15 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Green  #15 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import bold  #15 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import color  #15 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import colorDull  #15 (line in Coconut source)
from prelude.Text.Trifecta.Delta import Columns  #16 (line in Coconut source)
from prelude.Text.Trifecta.Delta import Delta  #16 (line in Coconut source)
from prelude.Text.Trifecta.Delta import Directed  #16 (line in Coconut source)
from prelude.Text.Trifecta.Delta import Lines as _LinesDelta  #16 (line in Coconut source)
from prelude.Text.Trifecta.Delta import bytes_  #16 (line in Coconut source)
from prelude.Text.Trifecta.Delta import column  #16 (line in Coconut source)
from prelude.Text.Trifecta.Delta import delta  #16 (line in Coconut source)
from prelude.Text.Trifecta.Delta import near  #16 (line in Coconut source)


class Lines(_coconut.NamedTuple("Lines", [("low", 'int'), ("high", 'int'), ("top", 'int'), ("bottom", 'int'), ("cells", 'T.Mapping[(_coconut.typing.Tuple[int, int]), (_coconut.typing.Tuple[T.Any, str])]')])):  #21 (line in Coconut source)
    """
    type Lines = Array (Int, Int64) ([SGR], Char)
    -- what to draw on: columns low to high of lines top to bottom, with the
    --  styles and the character of each place that has one
    """  #32 (line in Coconut source)


    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('low', 'high', 'top', 'bottom', 'cells')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        low: int  #21 (line in Coconut source)
        high: int  #21 (line in Coconut source)
        top: int  #21 (line in Coconut source)
        bottom: int  #21 (line in Coconut source)
        cells: T.Mapping[(_coconut.typing.Tuple[int, int]), (_coconut.typing.Tuple[T.Any, str])]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high, top, bottom, cells,) = _coconut.data_field_getters(5)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high', 'top', 'bottom', 'cells'))  #21 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    Drawing = _coconut.TypeAliasType("Drawing", '_coconut.typing.Callable[[Lines], Lines]')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    Drawing = _coconut_type_alias('Drawing', '_coconut.typing.Callable[[Lines], Lines]', _coconut.globals())  #35 (line in Coconut source)



class Rendering(_coconut.NamedTuple("Rendering", [("place", 'Delta'), ("lineLength", 'int'), ("lineBytes", 'int'), ("line", 'Drawing'), ("overlays", '_coconut.typing.Callable[[Delta, Lines], Lines]')])):  #38 (line in Coconut source)
    """
    data Rendering = Rendering Delta Int64 Int64 (Lines -> Lines) (Delta -> Lines -> Lines)
    -- a line, and what's drawn on top of it, which <> puts together
    """  #48 (line in Coconut source)

    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('place', 'lineLength', 'lineBytes', 'line', 'overlays')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        place: Delta  #38 (line in Coconut source)
        lineLength: int  #38 (line in Coconut source)
        lineBytes: int  #38 (line in Coconut source)
        line: Drawing  #38 (line in Coconut source)
        overlays: _coconut.typing.Callable[[Delta, Lines], Lines]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (place, lineLength, lineBytes, line, overlays,) = _coconut.data_field_getters(5)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

    def __delta__(self) -> Delta:  #50 (line in Coconut source)
        return self.place  #50 (line in Coconut source)


    def __render__(self) -> Rendering:  #52 (line in Coconut source)
        return self  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    def __mempty__() -> Rendering:  #55 (line in Coconut source)
        return emptyRendering  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __mappend__(self, other: Rendering) -> Rendering:  #57 (line in Coconut source)
        _coconut_where_base_0 = other if _nowhere(self) and self.lineLength == 0 else self  #61 (line in Coconut source)

        return _coconut_tail_call_of(_coconut_where_base_0._replace)(  #58 (line in Coconut source)
            overlays=lambda d, lines: self.overlays(d, other.overlays(d, lines)))  #59 (line in Coconut source)


    def __repr__(self) -> str:  #63 (line in Coconut source)
        return f"Rendering({self.place!r}, {self.lineLength}, {self.lineBytes}, ...)"  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('place', 'lineLength', 'lineBytes', 'line', 'overlays'))  #64 (line in Coconut source)

def _nowhere(r: Rendering) -> bool:  #67 (line in Coconut source)
    return (isinstance)(r.place, Columns) and r.place.columns == 0 == r.place.size  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nowhere)  #67 (line in Coconut source)


emptyRendering = Rendering(Columns(0, 0), 0, 0, ident, lambda _, lines: lines)  #71 (line in Coconut source)


def nullRendering(r: Rendering) -> bool:  #74 (line in Coconut source)
    """
    nullRendering :: Rendering -> Bool
    """  #77 (line in Coconut source)
    return _nowhere(r) and r.lineLength == 0 == r.lineBytes  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullRendering)  #74 (line in Coconut source)


def draw(styles: _coconut.typing.Sequence[T.Any], y: int, x: int, s: str, lines: Lines) -> Lines:  #81 (line in Coconut source)
    """
    draw :: [SGR] -> Int -> Int64 -> String -> Lines -> Lines
    -- a text at a column of a line, with < or > in place of what doesn't fit
    """  #85 (line in Coconut source)
    _coconut_where_inside_0 = range(lines.low, lines.high + 1)  #98 (line in Coconut source)
    _coconut_where_cut_0 = [bold, *styles]  #99 (line in Coconut source)


    return lines if not s else Lines(  #86 (line in Coconut source)
        lines.low,  #87 (line in Coconut source)
        lines.high,  #88 (line in Coconut source)
        min(lines.top, y),  #89 (line in Coconut source)
        max(lines.bottom, y), {  #90 (line in Coconut source)
            **lines.cells,  #92 (line in Coconut source)
            **{(y, n): (styles, c) for n, c in enumerate(s, x) if n in _coconut_where_inside_0},  #93 (line in Coconut source)
            **({(y, lines.low): (_coconut_where_cut_0, "<")} if x < lines.low else {}),  #94 (line in Coconut source)
            **({(y, lines.high): (_coconut_where_cut_0, ">")} if x + len(s) - 1 > lines.high else {})})  #95 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw)  #81 (line in Coconut source)


def rendered(d: Delta, line: _coconut.typing.Union[str, bytes]) -> Rendering:  #102 (line in Coconut source)
    """
    rendered :: Source s => Delta -> s -> Rendering
    -- the line of a text that d is in
    """  #106 (line in Coconut source)
    _coconut_where_text_0 = line.decode("utf-8", "replace") if (_coconut.isinstance)(line, bytes) else line  #108 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_newline_0, _coconut_where___0 = _coconut_where_text_0.partition("\n")  #109 (line in Coconut source)
    _coconut_where_shown_0 = _coconut_where_first_0.expandtabs(8)  #110 (line in Coconut source)
    _coconut_where_end_0 = "" if _coconut_where_newline_0 else "<EOF>"  #111 (line in Coconut source)
    _coconut_where_length_0 = len(_coconut_where_shown_0) + len(_coconut_where_end_0)  #112 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def _coconut_lambda_0(lines: Lines) -> Lines:  #113 (line in Coconut source)
        return _coconut_tail_call_of((draw))([colorDull(Blue()), bold], 0, len(_coconut_where_shown_0),  #115 (line in Coconut source)
            _coconut_where_end_0, draw([], 0, 0, _coconut_where_shown_0, lines))  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Lines": lambda: Lines})  #113 (line in Coconut source)



    _coconut_where_drawing_0 = _coconut_lambda_0  #113 (line in Coconut source)


    return Rendering(d, _coconut_where_length_0, bytes_(_coconut_where_first_0), _coconut_where_drawing_0, lambda _, lines: lines)  #107 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rendered)  #102 (line in Coconut source)


if TYPE_CHECKING:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def render(x: T.Any) -> Rendering:  #119 (line in Coconut source)
        """
    render :: Renderable t => t -> Rendering
    """  #119 (line in Coconut source)

        return x.__render__()  #124 (line in Coconut source)


else:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Rendering'})  #119 (line in Coconut source)
    def render(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """
    render :: Renderable t => t -> Rendering
    """  #119 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #124 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)

                return _coconut_tail_call_of(x.__render__)()  #124 (line in Coconut source)



        if _coconut_match_check_0 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def render', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




@_coconut_tco  #127 (line in Coconut source)
def over(drawing: _coconut.typing.Callable[[Delta, Lines], Lines], r: Rendering) -> Rendering:  #127 (line in Coconut source)
    """
    (.#) :: (Delta -> Lines -> Lines) -> Rendering -> Rendering
    -- draws something on top of a rendering
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(r._replace)(overlays=lambda d, lines: drawing(d, r.overlays(d, lines)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over)  #127 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def ifNear(here: T.Any, drawing: Drawing, there: T.Any, lines: Lines) -> Lines:  #135 (line in Coconut source)
    """
    ifNear :: Delta -> (Lines -> Lines) -> Delta -> Lines -> Lines
    -- draws something if two places are in the same line
    """  #139 (line in Coconut source)
    if (near)(here, there):  #140 (line in Coconut source)
        return _coconut_tail_call_of(drawing)(lines)  #140 (line in Coconut source)
    return lines  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifNear)  #135 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def prettyRendering(r: Rendering) -> Doc:  #143 (line in Coconut source)
    """
    prettyRendering :: Rendering -> Doc AnsiStyle
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(nesting)(lambda k: pageWidth(lambda width: align(_pretty(  #147 (line in Coconut source)
        r, (width.lineLength if (isinstance)(width, AvailablePerLine) else 80) - k))))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyRendering)  #143 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _pretty(r: Rendering, width: int) -> Doc:  #152 (line in Coconut source)
    _coconut_where_here_0 = r.place  #165 (line in Coconut source)
    _coconut_where_n_0 = str(_coconut_where_here_0.lines + 1 if (isinstance)(_coconut_where_here_0, (_LinesDelta, Directed)) else 1)  #166 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = _window(  #167 (line in Coconut source)
        column(_coconut_where_here_0), r.lineLength, min(max(width - 5 - len(_coconut_where_n_0), 30), 200))  #168 (line in Coconut source)
    _coconut_where_lines_0 = r.overlays(_coconut_where_here_0, r.line(Lines(_coconut_where_low_0, _coconut_where_high_0, 0, 0, {})))  #170 (line in Coconut source)
    _coconut_where_number_0 = (_coconut_op_U3c_U2b_U3e)(pretty(_coconut_where_n_0), pretty("|"))  #171 (line in Coconut source)
    _coconut_where_margin_0 = (_coconut_op_U3c_U2b_U3e)(fill(len(_coconut_where_n_0), pretty(" ")), pretty("|"))  #172 (line in Coconut source)


    return _coconut_tail_call_of(vsep)([((_coconut_op_U3c_U2b_U3e)(  #153 (line in Coconut source)
            annotate(colorDull(Blue()), _coconut_where_number_0 if y == 0 else _coconut_where_margin_0),  #155 (line in Coconut source)
            hcat([  #156 (line in Coconut source)
                _styled(styles, "".join([c for _, c in cells]))  #157 (line in Coconut source)
                for styles, cells in _runs(  #158 (line in Coconut source)
                    (_coconut_where_lines_0.cells.get((y, x), ([], " ")) for x in range(_coconut_where_low_0, _coconut_where_high_0 + 1)))])))  #159 (line in Coconut source)
        for y in range(_coconut_where_lines_0.top, _coconut_where_lines_0.bottom + 1)])  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pretty)  #152 (line in Coconut source)


def _runs(cells: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, str])]) -> T.List[(_coconut.typing.Tuple[T.Any, T.List[(_coconut.typing.Tuple[T.Any, str])]])]:  #175 (line in Coconut source)
    """Puts cells next to each other that have the same styles together."""  #176 (line in Coconut source)
    return reduce(  #177 (line in Coconut source)
        lambda runs, cell: (  #178 (line in Coconut source)
            [*runs[:-1], (cell[0], [*runs[-1][1], cell])]  #179 (line in Coconut source)
            if runs and runs[-1][0] == cell[0] else [*runs, (cell[0], [cell,])]),  #180 (line in Coconut source)
        cells,  #182 (line in Coconut source)
        T.cast(T.Any, []))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs)  #175 (line in Coconut source)


def _styled(styles: _coconut.typing.Sequence[T.Any], s: str) -> Doc:  #187 (line in Coconut source)
    return reduce(lambda doc, style: annotate(style, doc), styles, pretty(s))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_styled)  #187 (line in Coconut source)


def _window(c: int, length: int, width: int) -> (_coconut.typing.Tuple[int, int]):  #191 (line in Coconut source)
    return ((0, min(width, length)) if c <= width // 2  #192 (line in Coconut source)
        else (max(length - width, 0), max(length, width)) if c + width // 2 >= length  #193 (line in Coconut source)
        else (c - width // 2, c + width // 2))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_window)  #191 (line in Coconut source)


class Caret(_coconut.NamedTuple("Caret", [("place", 'Delta'), ("line", 'str')])):  #198 (line in Coconut source)
    """
    data Caret = Caret Delta ByteString
    -- a place in a line
    """  #202 (line in Coconut source)

    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ('place', 'line')  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        place: Delta  #198 (line in Coconut source)
        line: str  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (place, line,) = _coconut.data_field_getters(2)  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)

    def __delta__(self) -> Delta:  #204 (line in Coconut source)
        return self.place  #204 (line in Coconut source)


    @_coconut_tco  #206 (line in Coconut source)
    def __render__(self) -> Rendering:  #206 (line in Coconut source)
        return _coconut_tail_call_of(renderingCaret)(self.place, self.line)  #206 (line in Coconut source)


    def __mappend__(self, other: Caret) -> Caret:  #208 (line in Coconut source)
        return self  #208 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('place', 'line'))  #208 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def drawCaret(p: Delta, d: Delta, lines: Lines) -> Lines:  #211 (line in Coconut source)
    """
    drawCaret :: Delta -> Delta -> Lines -> Lines
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(ifNear)(p, _coconut_partial(draw, [colorDull(Green()),], 1, column(p), "^"), d, lines)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawCaret)  #211 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def addCaret(p: Delta, r: Rendering) -> Rendering:  #218 (line in Coconut source)
    """
    addCaret :: Delta -> Rendering -> Rendering
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of((over))(_coconut_partial(drawCaret, p), r)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addCaret)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def renderingCaret(d: Delta, line: str) -> Rendering:  #225 (line in Coconut source)
    """
    renderingCaret :: Delta -> ByteString -> Rendering
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(addCaret)(d, rendered(d, line))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderingCaret)  #225 (line in Coconut source)


class Span(_coconut.NamedTuple("Span", [("start", 'Delta'), ("end", 'Delta'), ("line", 'str')])):  #232 (line in Coconut source)
    """
    data Span = Span Delta Delta ByteString
    -- what's between two places, and the line that the first one is in
    """  #236 (line in Coconut source)

    __slots__ = ()  #232 (line in Coconut source)
    _coconut_is_data = True  #232 (line in Coconut source)
    __match_args__ = ('start', 'end', 'line')  #232 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #232 (line in Coconut source)
    def __eq__(self, other):  #232 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #232 (line in Coconut source)
    def __hash__(self):  #232 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #232 (line in Coconut source)
    if not TYPE_CHECKING:  #232 (line in Coconut source)
        start: Delta  #232 (line in Coconut source)
        end: Delta  #232 (line in Coconut source)
        line: str  #232 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #232 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #232 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #232 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #232 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #232 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end, line,) = _coconut.data_field_getters(3)  #232 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #232 (line in Coconut source)

    def __delta__(self) -> Delta:  #238 (line in Coconut source)
        return self.start  #238 (line in Coconut source)


    @_coconut_tco  #240 (line in Coconut source)
    def __render__(self) -> Rendering:  #240 (line in Coconut source)
        return _coconut_tail_call_of(addSpan)(self.start, self.end, rendered(self.start, self.line))  #241 (line in Coconut source)


    def __mappend__(self, other: Span) -> Span:  #243 (line in Coconut source)
        return Span(self.start, other.end, self.line)  #243 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end', 'line'))  #243 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def drawSpan(start: Delta, end: Delta, d: Delta, lines: Lines) -> Lines:  #246 (line in Coconut source)
    """
    drawSpan :: Delta -> Delta -> Delta -> Lines -> Lines
    """  #249 (line in Coconut source)
    _coconut_where_low_1, _coconut_where_high_1 = min(start, end), max(start, end)  #256 (line in Coconut source)
    _coconut_where_nearLow_0, _coconut_where_nearHigh_0 = (near)(_coconut_where_low_1, d), (near)(_coconut_where_high_1, d)  #257 (line in Coconut source)


    if _coconut_where_nearLow_0 and _coconut_where_nearHigh_0:  #252 (line in Coconut source)
        return _coconut_tail_call_of(_tildes)(column(_coconut_where_low_1), column(_coconut_where_high_1) - column(_coconut_where_low_1), lines)  #252 (line in Coconut source)
    if _coconut_where_nearLow_0:  #252 (line in Coconut source)
        return _coconut_tail_call_of(_tildes)(column(_coconut_where_low_1), lines.high - column(_coconut_where_low_1) + 1, lines)  #252 (line in Coconut source)
    if _coconut_where_nearHigh_0:  #253 (line in Coconut source)
        return _coconut_tail_call_of(_tildes)(-1, column(_coconut_where_high_1) + 1, lines)  #253 (line in Coconut source)
    return lines  #253 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawSpan)  #246 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def _tildes(x: int, n: int, lines: Lines) -> Lines:  #260 (line in Coconut source)
    return _coconut_tail_call_of(draw)([color(Green()),], 1, x, "~" * n, lines)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tildes)  #260 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def addSpan(start: Delta, end: Delta, r: Rendering) -> Rendering:  #264 (line in Coconut source)
    """
    addSpan :: Delta -> Delta -> Rendering -> Rendering
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of((over))(_coconut_partial(drawSpan, start, end), r)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addSpan)  #264 (line in Coconut source)


class Fixit(_coconut.NamedTuple("Fixit", [("span", 'Span'), ("replacement", 'str')])):  #271 (line in Coconut source)
    """
    data Fixit = Fixit { _fixitSpan :: Span, _fixitReplacement :: ByteString }
    -- what to write in place of something
    """  #275 (line in Coconut source)

    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('span', 'replacement')  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        span: Span  #271 (line in Coconut source)
        replacement: str  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (span, replacement,) = _coconut.data_field_getters(2)  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)

    def __delta__(self) -> Delta:  #277 (line in Coconut source)
        return self.span.start  #277 (line in Coconut source)


    @_coconut_tco  #279 (line in Coconut source)
    def __render__(self) -> Rendering:  #279 (line in Coconut source)
        return _coconut_tail_call_of(addFixit)(  #280 (line in Coconut source)
            self.span.start,  #281 (line in Coconut source)
            self.span.end,  #282 (line in Coconut source)
            self.replacement,  #283 (line in Coconut source)
            rendered(self.span.start, self.span.line))  #284 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('span', 'replacement'))  #280 (line in Coconut source)

@_coconut_tco  #288 (line in Coconut source)
def drawFixit(start: Delta, end: Delta, new: str, d: Delta, lines: Lines) -> Lines:  #288 (line in Coconut source)
    """
    drawFixit :: Delta -> Delta -> String -> Delta -> Lines -> Lines
    """  #291 (line in Coconut source)
    _coconut_where_low_2 = min(start, end)  #298 (line in Coconut source)


    return _coconut_tail_call_of(ifNear)(  #292 (line in Coconut source)
        _coconut_where_low_2, _coconut_partial(draw, [color(Blue()),], 2, column(_coconut_where_low_2), new),  #294 (line in Coconut source)
        d,  #295 (line in Coconut source)
        drawSpan(start, end, d, lines))  #296 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawFixit)  #288 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def addFixit(start: Delta, end: Delta, new: str, r: Rendering) -> Rendering:  #301 (line in Coconut source)
    """
    addFixit :: Delta -> Delta -> String -> Rendering -> Rendering
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of((over))(_coconut_partial(drawFixit, start, end, new), r)  #305 (line in Coconut source)


# Values with where they're from:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addFixit)  #301 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #311 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #316 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #326 (line in Coconut source)
if TYPE_CHECKING:  #311 (line in Coconut source)
    class _coconut_data_fields_Rendered(_coconut.typing.Tuple['_coconut_typevar_A_0', 'Rendering'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #311 (line in Coconut source)
        __match_args__ = ('x', 'rendering')  #311 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', rendering: 'Rendering'):  #311 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #311 (line in Coconut source)
        @_coconut.property  #311 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #311 (line in Coconut source)
            raise _coconut.NotImplementedError()  #311 (line in Coconut source)
        @_coconut.property  #311 (line in Coconut source)
        def rendering(self) -> 'Rendering':  #311 (line in Coconut source)
            raise _coconut.NotImplementedError()  #311 (line in Coconut source)
else:  #311 (line in Coconut source)
    class _coconut_data_fields_Rendered(_coconut.NamedTuple("Rendered", [("x", '_coconut_typevar_A_0'), ("rendering", 'Rendering')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #311 (line in Coconut source)
        __slots__ = ()  #311 (line in Coconut source)
class Rendered(_coconut_data_fields_Rendered[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #311 (line in Coconut source)
    """
    data Rendered a = a :@ Rendering
    """  #314 (line in Coconut source)

    __slots__ = ()  #311 (line in Coconut source)
    _coconut_is_data = True  #311 (line in Coconut source)
    __match_args__ = ('x', 'rendering')  #311 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #311 (line in Coconut source)
    def __eq__(self, other):  #311 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #311 (line in Coconut source)
    def __hash__(self):  #311 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #311 (line in Coconut source)
    if not TYPE_CHECKING:  #311 (line in Coconut source)
        x: _coconut_typevar_A_0  #311 (line in Coconut source)
        rendering: Rendering  #311 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #311 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #311 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #311 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #311 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #311 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #311 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, rendering,) = _coconut.data_field_getters(2)  #311 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #311 (line in Coconut source)

    def __fmap__(  #316 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Rendered[_coconut_typevar_B_0]:  #317 (line in Coconut source)
        return Rendered(  #316 (line in Coconut source)
            func(self.x), self.rendering)  #317 (line in Coconut source)


    @_coconut_tco  #320 (line in Coconut source)
    def __delta__(self) -> Delta:  #320 (line in Coconut source)
        return _coconut_tail_call_of(delta)(self.rendering)  #320 (line in Coconut source)


    def __render__(self) -> Rendering:  #322 (line in Coconut source)
        return self.rendering  #322 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_A_0:  #324 (line in Coconut source)
        return self.x  #324 (line in Coconut source)


    def __extend__(self, func: _coconut.typing.Callable[[Rendered[_coconut_typevar_A_0]], _coconut_typevar_B_1]) -> Rendered[_coconut_typevar_B_1]:  #326 (line in Coconut source)
        return Rendered(func(self), self.rendering)  #327 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #329 (line in Coconut source)
        return [self.x,]  #329 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'rendering'))  #329 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #332 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #337 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #345 (line in Coconut source)
if TYPE_CHECKING:  #332 (line in Coconut source)
    class _coconut_data_fields_Careted(_coconut.typing.Tuple['_coconut_typevar_A_1', 'Caret'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #332 (line in Coconut source)
        __match_args__ = ('x', 'caret')  #332 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_1', caret: 'Caret'):  #332 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #332 (line in Coconut source)
        @_coconut.property  #332 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_1':  #332 (line in Coconut source)
            raise _coconut.NotImplementedError()  #332 (line in Coconut source)
        @_coconut.property  #332 (line in Coconut source)
        def caret(self) -> 'Caret':  #332 (line in Coconut source)
            raise _coconut.NotImplementedError()  #332 (line in Coconut source)
else:  #332 (line in Coconut source)
    class _coconut_data_fields_Careted(_coconut.NamedTuple("Careted", [("x", '_coconut_typevar_A_1'), ("caret", 'Caret')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #332 (line in Coconut source)
        __slots__ = ()  #332 (line in Coconut source)
class Careted(_coconut_data_fields_Careted[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #332 (line in Coconut source)
    """
    data Careted a = a :^ Caret
    """  #335 (line in Coconut source)

    __slots__ = ()  #332 (line in Coconut source)
    _coconut_is_data = True  #332 (line in Coconut source)
    __match_args__ = ('x', 'caret')  #332 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #332 (line in Coconut source)
    def __eq__(self, other):  #332 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #332 (line in Coconut source)
    def __hash__(self):  #332 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #332 (line in Coconut source)
    if not TYPE_CHECKING:  #332 (line in Coconut source)
        x: _coconut_typevar_A_1  #332 (line in Coconut source)
        caret: Caret  #332 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #332 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #332 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #332 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #332 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #332 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #332 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, caret,) = _coconut.data_field_getters(2)  #332 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #332 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_2]) -> Careted[_coconut_typevar_B_2]:  #337 (line in Coconut source)
        return Careted(func(self.x), self.caret)  #337 (line in Coconut source)


    @_coconut_tco  #339 (line in Coconut source)
    def __delta__(self) -> Delta:  #339 (line in Coconut source)
        return _coconut_tail_call_of(delta)(self.caret)  #339 (line in Coconut source)


    @_coconut_tco  #341 (line in Coconut source)
    def __render__(self) -> Rendering:  #341 (line in Coconut source)
        return _coconut_tail_call_of(render)(self.caret)  #341 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_A_1:  #343 (line in Coconut source)
        return self.x  #343 (line in Coconut source)


    def __extend__(self, func: _coconut.typing.Callable[[Careted[_coconut_typevar_A_1]], _coconut_typevar_B_3]) -> Careted[_coconut_typevar_B_3]:  #345 (line in Coconut source)
        return Careted(func(self), self.caret)  #346 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_1]:  #348 (line in Coconut source)
        return [self.x,]  #348 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'caret'))  #348 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #351 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #356 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #364 (line in Coconut source)
if TYPE_CHECKING:  #351 (line in Coconut source)
    class _coconut_data_fields_Spanned(_coconut.typing.Tuple['_coconut_typevar_A_2', 'Span'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #351 (line in Coconut source)
        __match_args__ = ('x', 'span')  #351 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_2', span: 'Span'):  #351 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #351 (line in Coconut source)
        @_coconut.property  #351 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_2':  #351 (line in Coconut source)
            raise _coconut.NotImplementedError()  #351 (line in Coconut source)
        @_coconut.property  #351 (line in Coconut source)
        def span(self) -> 'Span':  #351 (line in Coconut source)
            raise _coconut.NotImplementedError()  #351 (line in Coconut source)
else:  #351 (line in Coconut source)
    class _coconut_data_fields_Spanned(_coconut.NamedTuple("Spanned", [("x", '_coconut_typevar_A_2'), ("span", 'Span')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #351 (line in Coconut source)
        __slots__ = ()  #351 (line in Coconut source)
class Spanned(_coconut_data_fields_Spanned[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #351 (line in Coconut source)
    """
    data Spanned a = a :~ Span
    """  #354 (line in Coconut source)

    __slots__ = ()  #351 (line in Coconut source)
    _coconut_is_data = True  #351 (line in Coconut source)
    __match_args__ = ('x', 'span')  #351 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #351 (line in Coconut source)
    def __eq__(self, other):  #351 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #351 (line in Coconut source)
    def __hash__(self):  #351 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #351 (line in Coconut source)
    if not TYPE_CHECKING:  #351 (line in Coconut source)
        x: _coconut_typevar_A_2  #351 (line in Coconut source)
        span: Span  #351 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #351 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #351 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #351 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #351 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #351 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #351 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, span,) = _coconut.data_field_getters(2)  #351 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #351 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_4]) -> Spanned[_coconut_typevar_B_4]:  #356 (line in Coconut source)
        return Spanned(func(self.x), self.span)  #356 (line in Coconut source)


    @_coconut_tco  #358 (line in Coconut source)
    def __delta__(self) -> Delta:  #358 (line in Coconut source)
        return _coconut_tail_call_of(delta)(self.span)  #358 (line in Coconut source)


    @_coconut_tco  #360 (line in Coconut source)
    def __render__(self) -> Rendering:  #360 (line in Coconut source)
        return _coconut_tail_call_of(render)(self.span)  #360 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_A_2:  #362 (line in Coconut source)
        return self.x  #362 (line in Coconut source)


    def __extend__(self, func: _coconut.typing.Callable[[Spanned[_coconut_typevar_A_2]], _coconut_typevar_B_5]) -> Spanned[_coconut_typevar_B_5]:  #364 (line in Coconut source)
        return Spanned(func(self), self.span)  #365 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_2]:  #367 (line in Coconut source)
        return [self.x,]  #367 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'span'))  #367 (line in Coconut source)

__all__ = [  #370 (line in Coconut source)
    "addCaret",  #371 (line in Coconut source)
    "addFixit",  #372 (line in Coconut source)
    "addSpan",  #373 (line in Coconut source)
    "Caret",  #374 (line in Coconut source)
    "Careted",  #375 (line in Coconut source)
    "draw",  #376 (line in Coconut source)
    "drawCaret",  #377 (line in Coconut source)
    "drawFixit",  #378 (line in Coconut source)
    "Drawing",  #379 (line in Coconut source)
    "drawSpan",  #380 (line in Coconut source)
    "emptyRendering",  #381 (line in Coconut source)
    "Fixit",  #382 (line in Coconut source)
    "ifNear",  #383 (line in Coconut source)
    "Lines",  #384 (line in Coconut source)
    "nullRendering",  #385 (line in Coconut source)
    "over",  #386 (line in Coconut source)
    "prettyRendering",  #387 (line in Coconut source)
    "render",  #388 (line in Coconut source)
    "Rendered",  #389 (line in Coconut source)
    "rendered",  #390 (line in Coconut source)
    "Rendering",  #391 (line in Coconut source)
    "renderingCaret",  #392 (line in Coconut source)
    "Span",  #393 (line in Coconut source)
    "Spanned"]  #394 (line in Coconut source)
