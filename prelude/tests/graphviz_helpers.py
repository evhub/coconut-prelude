#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcf50e297

# Compiled with Coconut version 3.4.0-post_dev120
# This file was compiled from ../../prelude-source/tests/graphviz_helpers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
QuickCheck's arbitrary for graphviz's types, where not every value of a field
can be written as Dot code and read again as the same one (as in the graphviz
package's own tests).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev120', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.instances import instance  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.Data.GraphViz.Algorithms import COpts  #12 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Complete as A  #13 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import HTML as Html  #14 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Values as V  #15 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import HSV  #16 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import RGB  #16 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import RGBA  #16 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import SVG  #16 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import X11  #16 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import BrewerColor  #16 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import Color  #16 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import SVGColor  #16 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import WC  #16 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import X11Color  #16 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors.Brewer import BC  #28 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import ArrMod  #29 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import ArrowShape  #29 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import AType  #29 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.ColorScheme import BrewerName  #30 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.ColorScheme import BScheme  #30 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Internal import PN  #31 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Internal import compassLookup  #31 (line in Coconut source)
from prelude.Data.GraphViz.Internal.Util import isNumString  #32 (line in Coconut source)
from prelude.Data.GraphViz.Types import Canonical as Can  #33 (line in Coconut source)
from prelude.Data.GraphViz.Types import Generalised as Gen_  #34 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotEdge  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotNode  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types import EdgeAttrs  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types import GraphAttrs  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types import NodeAttrs  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types import Num  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types import Str  #35 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #44 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #44 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #44 (line in Coconut source)
from prelude.Test.QuickCheck import elements  #44 (line in Coconut source)
from prelude.Test.QuickCheck import frequency  #44 (line in Coconut source)
from prelude.Test.QuickCheck import listOf  #44 (line in Coconut source)
from prelude.Test.QuickCheck import listOf1  #44 (line in Coconut source)
from prelude.Test.QuickCheck import oneof  #44 (line in Coconut source)
from prelude.Test.QuickCheck import resize  #44 (line in Coconut source)
from prelude.Test.QuickCheck import sized  #44 (line in Coconut source)
from prelude.Test.QuickCheck import suchThat  #44 (line in Coconut source)
from prelude.base.deriving import constructors_of  #57 (line in Coconut source)
from prelude.util import field_types  #58 (line in Coconut source)

def _joined(first: str, rest: T.List[str]) -> str:  #60 (line in Coconut source)
    return first + "".join(rest)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #60 (line in Coconut source)


_LETTERS = "abcdefghijklmnopqrstuvwxyz'\" (),:\\"  #63 (line in Coconut source)

#: any text that isn't a bool
text: Gen[str] = suchThat(  #66 (line in Coconut source)
    liftA2(  #67 (line in Coconut source)
        _joined,  #68 (line in Coconut source)
        elements(list(_LETTERS)),  #69 (line in Coconut source)
        listOf(elements(list(f"{_LETTERS}.0123456789é<>[];-")))), (_coconut_complex_partial(_coconut_not_in, {1:  #70 (line in Coconut source)
    ("true", "false")}, 2, ())))  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)

positive: Gen[float] = arbitrary(float).__fmap__(lambda x: abs(x) + 0.5)  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _without(chars: str) -> Gen[str]:  #78 (line in Coconut source)
    return _coconut_tail_call_of(suchThat)(  #79 (line in Coconut source)
        text.__fmap__(lambda s: "".join([c for c in s if c not in chars])),  #80 (line in Coconut source)
        lambda s: bool(s) and s not in ("true", "false"))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #78 (line in Coconut source)


def _with(args: T.Any, x: T.Any) -> T.Any:  #85 (line in Coconut source)
    return (*args, x)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #85 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def limited(most: int, gen: Gen[_coconut_typevar_X_0]) -> Gen[_coconut_typevar_X_0]:  #88 (line in Coconut source)
    """A generator whose size is at most something."""  #89 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda n: resize(min(n, most), gen))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limited)  #88 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _fill(tp: T.Any, *gens: Gen[T.Any]) -> Gen[T.Any]:  #93 (line in Coconut source)
    """A constructor with generators for its fields."""  #94 (line in Coconut source)
    return _coconut_tail_call_of(reduce(  #95 (line in Coconut source)
        lambda made, gen: liftA2(_with, made, gen),  #96 (line in Coconut source)
        gens,  #97 (line in Coconut source)
        Gen.__pure__(())  #98 (line in Coconut source)
        ).__fmap__)(lambda args: tp(*args))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill)  #93 (line in Coconut source)


def _declare(tp: T.Any, gen: _coconut.typing.Callable[[], Gen[T.Any]]) -> None:  #102 (line in Coconut source)
    @instance(tp)  #103 (line in Coconut source)
    class _Arbitrary():  #104 (line in Coconut source)
        @staticmethod  #105 (line in Coconut source)
        @_coconut_tco  #106 (line in Coconut source)
        def __arbitrary__(*args: T.Any) -> Gen[T.Any]:  #106 (line in Coconut source)
            return _coconut_tail_call_of(gen)(*args)  #106 (line in Coconut source)



        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "Gen": lambda: Gen})  #106 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declare)  #102 (line in Coconut source)


def _is_int(x: float) -> bool:  #109 (line in Coconut source)
    return x == round(x)  #109 (line in Coconut source)


# Attributes' values:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_int)  #109 (line in Coconut source)


number: Gen[V.Number] = frequency([  #114 (line in Coconut source)
    (3, _fill(V.Dbl, suchThat(arbitrary(float), lambda x: not _is_int(x)))),  #115 (line in Coconut source)
    (1, _fill(V.Int, arbitrary(int)))])  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)
point2D: Gen[V.Point] = _fill(V.Point, positive, positive)  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)
port_name: Gen[PN] = _fill(PN, suchThat(_without(":"), lambda s: s not in compassLookup()))  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)

_declare(V.Number, _coconut_implicit_lambda(lambda _=None: number))  #121 (line in Coconut source)
_declare(PN, _coconut_implicit_lambda(lambda _=None: port_name))  #122 (line in Coconut source)
_declare(V.Rect, _coconut_implicit_lambda(lambda _=None: _fill(V.Rect, point2D, point2D)))  #123 (line in Coconut source)
_declare(  #124 (line in Coconut source)
    V.Point, _coconut_implicit_lambda(lambda _=None:  #125 (line in Coconut source)
    _fill(  #126 (line in Coconut source)
        V.Point,  #127 (line in Coconut source)
        positive,  #128 (line in Coconut source)
        positive,  #129 (line in Coconut source)
        oneof([Gen.__pure__(Nothing()), positive.__fmap__(Just)]),  #130 (line in Coconut source)
        arbitrary(bool))))  #131 (line in Coconut source)
_declare(V.DPoint, _coconut_implicit_lambda(lambda _=None: oneof([_fill(V.DVal, arbitrary(float)), _fill(V.PVal, point2D)])))  #134 (line in Coconut source)
_declare(  #135 (line in Coconut source)
    V.Label, _coconut_implicit_lambda(lambda _=None:  #136 (line in Coconut source)
    oneof([  #137 (line in Coconut source)
        _fill(V.StrLabel, text),  #138 (line in Coconut source)
        _fill(V.HtmlLabel, html_label),  #139 (line in Coconut source)
        _fill(  #140 (line in Coconut source)
            V.RecordLabel,  #141 (line in Coconut source)
            limited(  #142 (line in Coconut source)
                3,  #143 (line in Coconut source)
                suchThat(  #144 (line in Coconut source)
                    listOf1(_record_field(True)),  #145 (line in Coconut source)
                    lambda fields: not (  #146 (line in Coconut source)
                        len(fields) == 1 and (isinstance)(fields[0], V.FieldLabel)))))])))  #147 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _record_field(flips: bool) -> Gen[V.RecordField]:  #156 (line in Coconut source)
    return _coconut_tail_call_of(limited)(  #157 (line in Coconut source)
        3,  #158 (line in Coconut source)
        oneof([  #159 (line in Coconut source)
            *([_fill(V.FlipFields, listOf1(_record_field(False))),] if flips else []),  #160 (line in Coconut source)
            _fill(V.LabelledTarget, port_name, text),  #161 (line in Coconut source)
            _fill(V.PortName, port_name),  #162 (line in Coconut source)
            _fill(V.FieldLabel, text)]))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_field)  #156 (line in Coconut source)


_layer: Gen[V.LayerID] = _fill(  #168 (line in Coconut source)
    V.LRName,  #169 (line in Coconut source)
    suchThat(_without(" :\t,"), lambda s: s != "all" and not isNumString(True, s)))  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)
_layer_id: Gen[V.LayerID] = oneof([  #172 (line in Coconut source)
    Gen.__pure__(V.AllLayers()),  #173 (line in Coconut source)
    _fill(V.LRInt, arbitrary(int)),  #174 (line in Coconut source)
    _layer])  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)
_declare(V.LSep, _coconut_implicit_lambda(lambda _=None: Gen.__pure__(V.LSep(" :\t"))))  #177 (line in Coconut source)
_declare(V.LLSep, _coconut_implicit_lambda(lambda _=None: Gen.__pure__(V.LLSep(","))))  #178 (line in Coconut source)
_declare(V.LL, _coconut_implicit_lambda(lambda _=None: _fill(V.LL, listOf1(_layer))))  #179 (line in Coconut source)
_declare(V.LayerID, _coconut_implicit_lambda(lambda _=None: _layer_id))  #180 (line in Coconut source)
_declare(  #181 (line in Coconut source)
    V.Pos, _coconut_implicit_lambda(lambda _=None:  #182 (line in Coconut source)
    oneof([  #183 (line in Coconut source)
        _fill(V.PointPos, arbitrary(V.Point)),  #184 (line in Coconut source)
        _fill(  #185 (line in Coconut source)
            V.SplinePos,  #186 (line in Coconut source)
            suchThat(  #187 (line in Coconut source)
                listOf1(arbitrary(V.Spline)),  #188 (line in Coconut source)
                lambda splines: not (  #189 (line in Coconut source)
                    len(splines) == 1  #190 (line in Coconut source)
                    and splines[0].endPoint == Nothing()  #191 (line in Coconut source)
                    and splines[0].startPoint == Nothing()  #192 (line in Coconut source)
                    and len(splines[0].splinePoints) == 1)))])))  #193 (line in Coconut source)
_maybe_point: Gen[T.Any] = oneof([  #199 (line in Coconut source)
    Gen.__pure__(Nothing()),  #200 (line in Coconut source)
    arbitrary(V.Point).__fmap__(Just)])  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)
_declare(  #203 (line in Coconut source)
    V.Spline, _coconut_implicit_lambda(lambda _=None:  #204 (line in Coconut source)
    _fill(  #205 (line in Coconut source)
        V.Spline,  #206 (line in Coconut source)
        _maybe_point,  #207 (line in Coconut source)
        _maybe_point,  #208 (line in Coconut source)
        limited(12, suchThat(listOf(arbitrary(V.Point)), lambda ps: len(ps) % 3 == 1)))))  #209 (line in Coconut source)
_style_text = _without("(), ")  #212 (line in Coconut source)
_plain_styles = [con() for con in constructors_of(V.StyleName) if con is not V.DD]  #213 (line in Coconut source)
_declare(  #214 (line in Coconut source)
    V.StyleName, _coconut_implicit_lambda(lambda _=None:  #215 (line in Coconut source)
    oneof([  #216 (line in Coconut source)
        elements(_plain_styles),  #217 (line in Coconut source)
        _fill(  #218 (line in Coconut source)
            V.DD,  #219 (line in Coconut source)
            suchThat(  #220 (line in Coconut source)
                _style_text,  #221 (line in Coconut source)
                lambda s: s not in (  #222 (line in Coconut source)
                    "dashed dotted solid bold invis filled striped wedged diagonals rounded tapered radial"  #223 (line in Coconut source)
                ).split()))])))  #224 (line in Coconut source)
_declare(  #229 (line in Coconut source)
    V.SItem, _coconut_implicit_lambda(lambda _=None: _fill(V.SItem, arbitrary(V.StyleName), limited(5, listOf(_style_text)))))  #230 (line in Coconut source)
_declare(  #232 (line in Coconut source)
    V.FocusType, _coconut_implicit_lambda(lambda _=None:  #233 (line in Coconut source)
    oneof([_fill(V.XY, arbitrary(V.Point)), _fill(V.NodeFocus, _without(","))])))  #234 (line in Coconut source)
_declare(V.Paths, _coconut_implicit_lambda(lambda _=None: _fill(V.Paths, listOf1(_without(":;")))))  #236 (line in Coconut source)
_declare(  #237 (line in Coconut source)
    V.Ratios, _coconut_implicit_lambda(lambda _=None:  #238 (line in Coconut source)
    oneof([  #239 (line in Coconut source)
        _fill(V.AspectRatio, positive),  #240 (line in Coconut source)
        elements([V.FillRatio(), V.CompressRatio(), V.ExpandRatio(), V.AutoRatio()])])))  #241 (line in Coconut source)
_declare(V.Root, _coconut_implicit_lambda(lambda _=None: oneof([  #244 (line in Coconut source)
    elements([V.IsCentral(), V.NotCentral()]),  #245 (line in Coconut source)
    _fill(V.NodeName, text)])))  #246 (line in Coconut source)

_byte = choose((0, 255))  #249 (line in Coconut source)
_zero_one = choose((0.0, 1.0))  #250 (line in Coconut source)
_scheme = _fill(BScheme, arbitrary(BrewerName), _byte)  #251 (line in Coconut source)
color: Gen[Color] = oneof([  #252 (line in Coconut source)
    _fill(RGB, _byte, _byte, _byte),  #253 (line in Coconut source)
    _fill(RGBA, _byte, _byte, _byte, _byte),  #254 (line in Coconut source)
    _fill(HSV, _zero_one, _zero_one, _zero_one),  #255 (line in Coconut source)
    _fill(X11Color, elements(X11.x11Names)),  #256 (line in Coconut source)
    _fill(SVGColor, elements(SVG.svgNames)),  #257 (line in Coconut source)
    _fill(BrewerColor, _fill(BC, _scheme, _byte))])  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #252 (line in Coconut source)
_declare(Color, _coconut_implicit_lambda(lambda _=None: color))  #260 (line in Coconut source)
_declare(BScheme, _coconut_implicit_lambda(lambda _=None: _scheme))  #261 (line in Coconut source)
_declare(  #262 (line in Coconut source)
    AType, _coconut_implicit_lambda(lambda _=None:  #263 (line in Coconut source)
    _fill(  #264 (line in Coconut source)
        AType,  #265 (line in Coconut source)
        limited(4, listOf1(liftA2((_coconut_comma_op), arbitrary(ArrMod), arbitrary(ArrowShape)))))))  #266 (line in Coconut source)


# HTML labels:


_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Html.Side]  #274 (line in Coconut source)
html_attributes: Gen[T.Any] = limited(  #274 (line in Coconut source)
    5,  #275 (line in Coconut source)
    listOf(  #276 (line in Coconut source)
        oneof([  #277 (line in Coconut source)
            _fill(  #278 (line in Coconut source)
                Html.Sides,  #279 (line in Coconut source)
                limited(4, arbitrary(_coconut.Annotated['_coconut.typing.Sequence[Html.Side]', _coconut_type_expr_0])).__fmap__(  #280 (line in Coconut source)
                    lambda xs: list(dict.fromkeys(xs)))), *(  #281 (line in Coconut source)
                _fill(  #285 (line in Coconut source)
                    con,  #286 (line in Coconut source)
                    text  #287 (line in Coconut source)
                    if con in (  #288 (line in Coconut source)
                        Html.Face,  #289 (line in Coconut source)
                        Html.HRef,  #290 (line in Coconut source)
                        Html.ID,  #291 (line in Coconut source)
                        Html.Src,  #292 (line in Coconut source)
                        Html.Target,  #293 (line in Coconut source)
                        Html.Title)  #294 (line in Coconut source)
                    else choose((0, 255))  #296 (line in Coconut source)
                    if con in (  #297 (line in Coconut source)
                        Html.Border,  #298 (line in Coconut source)
                        Html.CellBorder,  #299 (line in Coconut source)
                        Html.CellPadding,  #300 (line in Coconut source)
                        Html.CellSpacing)  #301 (line in Coconut source)
                    else choose((0, 65535))  #303 (line in Coconut source)
                    if con in (Html.ColSpan, Html.RowSpan, Html.Height, Html.Width)  #304 (line in Coconut source)
                    else arbitrary(con).__fmap__(_coconut.operator.itemgetter((0))))  #305 (line in Coconut source)
                for con in constructors_of(Html.Attribute)  #307 (line in Coconut source)
                if con is not Html.Sides)])))  #308 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #274 (line in Coconut source)


def _same_kind(x: T.Any, y: T.Any) -> bool:  #315 (line in Coconut source)
    return type(x) is type(y) and not ((isinstance)(x, Html.Format) and x.format != y.format)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_kind)  #315 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def _html_text(fonts: bool) -> Gen[T.Any]:  #319 (line in Coconut source)
    """Items, without two of the same kind beside each other."""  #320 (line in Coconut source)
    return _coconut_tail_call_of(limited(5, listOf1(_html_item(fonts))).__fmap__)(  #321 (line in Coconut source)
        lambda items: reduce(_unlike_last, items, []))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_text)  #319 (line in Coconut source)


def _unlike_last(kept: T.Any, item: T.Any) -> T.Any:  #326 (line in Coconut source)
    return kept if kept and _same_kind(kept[-1], item) else [*kept, item]  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlike_last)  #326 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def _html_item(fonts: bool) -> Gen[T.Any]:  #330 (line in Coconut source)
    return _coconut_tail_call_of(limited)(  #331 (line in Coconut source)
        2,  #332 (line in Coconut source)
        frequency([(  #333 (line in Coconut source)
                10,  #335 (line in Coconut source)
                _fill(  #336 (line in Coconut source)
                    Html.Str,  #337 (line in Coconut source)
                    suchThat(text.__fmap__(lambda s: " ".join(s.split())), bool))),  #338 (line in Coconut source)
            (10, _fill(Html.Newline, html_attributes)), *([  #341 (line in Coconut source)
                    (1, _fill(Html.Font, html_attributes, _html_text(False))),  #344 (line in Coconut source)
                    (3, _fill(Html.Format, arbitrary(Html._Format), _html_text(False)))]  #345 (line in Coconut source)
                if fonts  #347 (line in Coconut source)
                else [])]))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_item)  #330 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def _html(tables: bool) -> Gen[T.Any]:  #354 (line in Coconut source)
    return _coconut_tail_call_of(frequency)([  #355 (line in Coconut source)
        (20, _fill(Html.Text, _html_text(tables))),  #356 (line in Coconut source)
        *([(1, _fill(Html.Table, _table())),] if tables else [])])  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html)  #354 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def _table() -> Gen[T.Any]:  #361 (line in Coconut source)
    return _coconut_tail_call_of(_fill)(  #362 (line in Coconut source)
        Html.HTable,  #363 (line in Coconut source)
        oneof([Gen.__pure__(Nothing()), html_attributes.__fmap__(Just)]),  #364 (line in Coconut source)
        html_attributes,  #365 (line in Coconut source)
        limited(  #366 (line in Coconut source)
            4,  #367 (line in Coconut source)
            listOf1(  #368 (line in Coconut source)
                frequency([  #369 (line in Coconut source)
                    (5, _fill(Html.Cells, listOf1(_cell))),  #370 (line in Coconut source)
                    (1, Gen.__pure__(Html.HorizontalRule()))]))))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table)  #361 (line in Coconut source)


_cell: Gen[T.Any] = frequency([  #378 (line in Coconut source)
    (5, _fill(Html.LabelCell, html_attributes, _html(False))),  #379 (line in Coconut source)
    (3, _fill(Html.ImgCell, html_attributes, _fill(Html.Img, html_attributes))),  #380 (line in Coconut source)
    (1, Gen.__pure__(Html.VerticalRule()))])  #381 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #378 (line in Coconut source)

html_label: Gen[Html.Label] = _html(True)  #384 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #384 (line in Coconut source)


# Attributes:

_NAME_LETTERS = "abcdefghijklmnopqrstuvwxyz_"  #389 (line in Coconut source)

_SPECIAL = {  #391 (line in Coconut source)
    A.BgColor: listOf1(arbitrary(WC)),  #392 (line in Coconut source)
    A.Color: listOf1(arbitrary(WC)),  #393 (line in Coconut source)
    A.FillColor: listOf1(arbitrary(WC)),  #394 (line in Coconut source)
    A.RankSep: listOf1(arbitrary(float)),  #395 (line in Coconut source)
    A.Rects: listOf1(arbitrary(V.Rect)),  #396 (line in Coconut source)
    A.Style: limited(20, listOf1(arbitrary(V.SItem))),  #397 (line in Coconut source)
    A.Vertices: listOf1(arbitrary(V.Point)),  #398 (line in Coconut source)
    A.Layer: listOf1(arbitrary(V.LayerRangeElem)),  #399 (line in Coconut source)
    A.LayerSelect: listOf1(arbitrary(V.LayerRangeElem))}  #400 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def _attribute(con: T.Any) -> Gen[A.Attribute]:  #404 (line in Coconut source)
    return _coconut_tail_call_of(_fill)(con, ((  #405 (line in Coconut source)
        text if field_types(con)["value"] is str else arbitrary(con).__fmap__(_coconut.operator.itemgetter((0)))) if  #406 (line in Coconut source)
        (__coconut_none_coalesce_0__ := _SPECIAL.get(con)) is None else __coconut_none_coalesce_0__))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attribute)  #404 (line in Coconut source)


_unknown: Gen[A.Attribute] = _fill(  #410 (line in Coconut source)
    A.UnknownAttribute,  #411 (line in Coconut source)
    suchThat(  #412 (line in Coconut source)
        liftA2(  #413 (line in Coconut source)
            _joined,  #414 (line in Coconut source)
            elements(list(_NAME_LETTERS)),  #415 (line in Coconut source)
            listOf(elements(list(f"{_NAME_LETTERS}0123456789")))),  #416 (line in Coconut source)
        A.validUnknown),  #418 (line in Coconut source)
    text)  #420 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #410 (line in Coconut source)

by_constructor: T.Mapping[T.Any, Gen[A.Attribute]] = {  #423 (line in Coconut source)
    con: _unknown if con is A.UnknownAttribute else _attribute(con)  #424 (line in Coconut source)
    for con in constructors_of(A.Attribute)}  #425 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #423 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def attributes(pred: _coconut.typing.Callable[[A.Attribute], bool]) -> Gen[T.List[A.Attribute]]:  #429 (line in Coconut source)
    """
    Attributes that are used by something, without more than one of a kind,
    or those that change how others are read.
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(limited(  #434 (line in Coconut source)
        5,  #435 (line in Coconut source)
        listOf(  #436 (line in Coconut source)
            suchThat(  #437 (line in Coconut source)
                oneof(list(by_constructor.values())),  #438 (line in Coconut source)
                lambda a: pred(a) and not (isinstance)(a, _MODAL)))  #439 (line in Coconut source)
        ).__fmap__)(lambda found: list({type(a): a for a in found}.values()))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributes)  #429 (line in Coconut source)


_MODAL = (A.ColorScheme, A.LayerSep, A.LayerListSep)  #445 (line in Coconut source)


# Graphs:


@_coconut_tco  #451 (line in Coconut source)
def _globals(for_graphs: _coconut.typing.Callable[[A.Attribute], bool]) -> Gen[T.Any]:  #451 (line in Coconut source)
    return _coconut_tail_call_of(oneof)([  #452 (line in Coconut source)
        _fill(GraphAttrs, attributes(for_graphs)),  #453 (line in Coconut source)
        _fill(NodeAttrs, attributes(A.usedByNodes)),  #454 (line in Coconut source)
        _fill(EdgeAttrs, attributes(A.usedByEdges))])  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_globals)  #451 (line in Coconut source)


graph_id: Gen[T.Any] = oneof([  #459 (line in Coconut source)
    _fill(Str, suchThat(text, lambda s: not isNumString(True, s))),  #460 (line in Coconut source)
    _fill(Num, number)])  #461 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #459 (line in Coconut source)
_maybe_id: Gen[T.Any] = oneof([Gen.__pure__(Nothing()), graph_id.__fmap__(Just)])  #463 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #463 (line in Coconut source)

_node: Gen[T.Any] = _fill(DotNode, arbitrary(int), attributes(A.usedByNodes))  #465 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #465 (line in Coconut source)
_edge: Gen[T.Any] = _fill(  #466 (line in Coconut source)
    DotEdge, arbitrary(int), arbitrary(int), attributes(A.usedByEdges))  #467 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #466 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def _statements(for_graphs: _coconut.typing.Callable[[A.Attribute], bool], subs: bool) -> Gen[T.Any]:  #471 (line in Coconut source)
    return _coconut_tail_call_of(_fill)(  #472 (line in Coconut source)
        Can.DotStmts,  #473 (line in Coconut source)
        limited(3, listOf(_globals(for_graphs))),  #474 (line in Coconut source)
        limited(  #475 (line in Coconut source)
            2, listOf(_sub(Can.DotSG, _coconut_complex_partial(_statements, {1: False}, 2, ())))  #476 (line in Coconut source)
        ) if subs else Gen.__pure__([]),  #477 (line in Coconut source)
        limited(5, listOf(_node)),  #478 (line in Coconut source)
        limited(5, listOf(_edge)))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statements)  #471 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def _generalised(for_graphs: _coconut.typing.Callable[[A.Attribute], bool], subs: bool) -> Gen[T.Any]:  #483 (line in Coconut source)
    return _coconut_tail_call_of(limited)(  #484 (line in Coconut source)
        8,  #485 (line in Coconut source)
        listOf(  #486 (line in Coconut source)
            frequency([*(  #487 (line in Coconut source)
                    [(1, _fill(Gen_.SG, _sub(Gen_.DotSG, _coconut_complex_partial(_generalised, {1: False}, 2, ())))),]  #489 (line in Coconut source)
                    if subs  #490 (line in Coconut source)
                    else []),  #491 (line in Coconut source)
                (3, _fill(Gen_.GA, _globals(for_graphs))),  #493 (line in Coconut source)
                (5, _fill(Gen_.DN, _node)),  #494 (line in Coconut source)
                (7, _fill(Gen_.DE, _edge))])))  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generalised)  #483 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def _sub(con: T.Any, statements: _coconut.typing.Callable[[_coconut.typing.Callable[[A.Attribute], bool]], Gen[T.Any]]) -> Gen[T.Any]:  #501 (line in Coconut source)
    return _coconut_tail_call_of(oneof)([  #502 (line in Coconut source)
        _fill(con, Gen.__pure__(is_cluster), _maybe_id, statements(pred))  #503 (line in Coconut source)
        for is_cluster, pred in [(True, A.usedByClusters), (False, A.usedBySubGraphs)]])  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sub)  #501 (line in Coconut source)


canonical_graph: Gen[Can.DotGraph[int]] = _fill(  #508 (line in Coconut source)
    Can.DotGraph,  #509 (line in Coconut source)
    arbitrary(bool),  #510 (line in Coconut source)
    arbitrary(bool),  #511 (line in Coconut source)
    _maybe_id,  #512 (line in Coconut source)
    _statements(A.usedByGraphs, True))  #513 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #508 (line in Coconut source)
generalised_graph: Gen[Gen_.DotGraph[int]] = _fill(  #515 (line in Coconut source)
    Gen_.DotGraph,  #516 (line in Coconut source)
    arbitrary(bool),  #517 (line in Coconut source)
    arbitrary(bool),  #518 (line in Coconut source)
    _maybe_id,  #519 (line in Coconut source)
    _generalised(A.usedByGraphs, True))  #520 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #515 (line in Coconut source)
options: Gen[COpts] = _fill(COpts, arbitrary(bool), arbitrary(bool))  #522 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #522 (line in Coconut source)
