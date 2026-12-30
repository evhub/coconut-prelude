#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2689d519

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../../../prelude-source/Data/GraphViz/Attributes/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Attributes: the attributes that are used the most, as functions.
The rest are in Attributes.Complete, and the names of colors are in
Attributes.Colors.X11 (and SVG and Brewer).

    from prelude.Data.GraphViz.Attributes.Colors.X11 import Crimson, LightGray

    [shape(BoxShape()), style(filled), fillColor(LightGray), textLabel("a node")]
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.instances import defines  #13 (line in Coconut source)
from prelude.base.instances import method  #13 (line in Coconut source)
from prelude.base.instances import noInstance  #13 (line in Coconut source)
from prelude.base.show import show  #14 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import HTML as Html  #15 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Values as V  #16 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Complete as A  #17 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import ArrMod  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import ArrowShape  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import ArrowType  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import AType  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import Box  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import BothSides  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import Crow  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import Diamond  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import DotArrow  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import Inv  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import NoArrow  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import OpenArrow  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import Tee  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import Vee  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import noMods  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import normal  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Arrows import openMod  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import toColor  #37 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import toWColor  #37 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import Attribute  #38 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Internal import PN  #39 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Assembly  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Back  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Both  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Box3D  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import BoxShape  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import CDS  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Circle  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Component  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import DiamondShape  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import DirType  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import DoubleCircle  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import DoubleOctagon  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Egg  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Ellipse  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import FivePovOverhang  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Folder  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Forward  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Hexagon  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import House  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import InEdges  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Insulator  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import InvHouse  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import InvTrapezium  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import InvTriangle  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import LArrow  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import LPromoter  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import MaxRank  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import MCircle  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import MDiamond  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import MinRank  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import MRecord  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import MSquare  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import NoDir  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import NoOverhang  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Note  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Octagon  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Order  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import OutEdges  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Parallelogram  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Pentagon  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import PlainText  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import PointShape  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Polygon  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import PrimerSite  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Promoter  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import ProteaseSite  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import ProteinStab  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import RankType  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import RArrow  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Record  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import RestrictionSite  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Ribosite  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import RNAStab  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import RPromoter  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import SameRank  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Septagon  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Shape  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Signature  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import SinkRank  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import SItem  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import SourceRank  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Square  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Star  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import StyleItem  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Tab  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Terminator  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import ThreePovOverhang  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Trapezium  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Triangle  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import TripleOctagon  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Underline  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import UTR  # NOQA (re-exported)  #40 (line in Coconut source)


# Labels:


if TYPE_CHECKING:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def toLabelValue(x: T.Any) -> V.Label:  #119 (line in Coconut source)
        """
    toLabelValue :: Labellable a => a -> Label
    -- text, numbers, Html Labels (or HTables, or lists of TextItems), and the
    --  RecordFields of a record can be labels, and so can what defines
    --  __toLabelValue__
    """  #119 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, PN, 'PN', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        if _coconut.isinstance(x, str):  #127 (line in Coconut source)
            _coconut_case_x_0 = x  #127 (line in Coconut source)
            return V.StrLabel(_coconut_case_x_0)  #127 (line in Coconut source)
        _coconut_case_item_0 = x  #128 (line in Coconut source)
        if _coconut.bool():  #128 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #128 (line in Coconut source)
            return V.StrLabel(show(_coconut_case_x_1))  #128 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(V.Label, _coconut.typing.cast(V.Label, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #129 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #129 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #129 (line in Coconut source)
            return _coconut_case_x_2  #129 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Html.Label, _coconut.typing.cast(Html.Label, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #130 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #130 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #130 (line in Coconut source)
            return V.HtmlLabel(_coconut_case_x_3)  #130 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Html.HTable, _coconut.typing.cast(Html.HTable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #131 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #131 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #131 (line in Coconut source)
            return V.HtmlLabel(Html.Table(_coconut_case_x_4))  #131 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(V.RecordField, _coconut.typing.cast(V.RecordField, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #132 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #132 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #132 (line in Coconut source)
            return V.RecordLabel([_coconut_case_x_5,])  #132 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(PN, _coconut.typing.cast(PN, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #133 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #133 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #133 (line in Coconut source)
            return V.RecordLabel([V.PortName(_coconut_case_x_6),])  #133 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #134 (line in Coconut source)
        if (defines)(_coconut_case_x_7, "__toLabelValue__"):  #134 (line in Coconut source)
            return method(_coconut_case_x_7, "__toLabelValue__")()  #134 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #135 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 2 and _coconut.bool():  #135 (line in Coconut source)
            port = label = _coconut_sentinel  #135 (line in Coconut source)
            _coconut_case_item_1 = x[0]  # pyright: ignore[reportGeneralTypeIssues]  #135 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, PN)  #135 (line in Coconut source)
            _coconut_case_item_2 = x[1]  # pyright: ignore[reportGeneralTypeIssues]  #135 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, str)  #135 (line in Coconut source)
            return V.RecordLabel(  #135 (line in Coconut source)
                [V.LabelledTarget(port, label),])  #136 (line in Coconut source)
        _coconut_case_item_3 = x  #138 (line in Coconut source)
        if _coconut.bool():  #139 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #138 (line in Coconut source)
            return (V.HtmlLabel(Html.Text(_coconut_case_x_8)) if _coconut_case_x_8 and  #139 (line in Coconut source)
                (isinstance)(_coconut_case_x_8[0], Html.TextItem)  #140 (line in Coconut source)
                else V.RecordLabel(_coconut_case_x_8))  #141 (line in Coconut source)
        _coconut_case_x_9 = _coconut_sentinel  #143 (line in Coconut source)
        return noInstance("Labellable", _coconut_case_x_9)  #143 (line in Coconut source)


else:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'V.Label'})  #119 (line in Coconut source)
    def toLabelValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """
    toLabelValue :: Labellable a => a -> Label
    -- text, numbers, Html Labels (or HTables, or lists of TextItems), and the
    --  RecordFields of a record can be labels, and so can what defines
    --  __toLabelValue__
    """  #119 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #119 (line in Coconut source)
        if not _coconut_match_check_0:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #127 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #127 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                x = _coconut_match_set_name_x  #127 (line in Coconut source)

                return _coconut_tail_call_of(V.StrLabel)(x)  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #128 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, (bool, int, float)):  #128 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                x = _coconut_match_set_name_x  #128 (line in Coconut source)

                return _coconut_tail_call_of(V.StrLabel)(show(x))  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #129 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, V.Label):  #129 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                x = _coconut_match_set_name_x  #129 (line in Coconut source)

                return x  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, Html.Label):  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                x = _coconut_match_set_name_x  #130 (line in Coconut source)

                return _coconut_tail_call_of(V.HtmlLabel)(x)  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #131 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, Html.HTable):  #131 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                x = _coconut_match_set_name_x  #131 (line in Coconut source)

                return _coconut_tail_call_of(V.HtmlLabel)(Html.Table(x))  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #132 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, V.RecordField):  #132 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                x = _coconut_match_set_name_x  #132 (line in Coconut source)

                return _coconut_tail_call_of(V.RecordLabel)([x,])  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #133 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, PN):  #133 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                x = _coconut_match_set_name_x  #133 (line in Coconut source)

                return _coconut_tail_call_of(V.RecordLabel)([V.PortName(x),])  #133 (line in Coconut source)

        if not _coconut_match_check_0:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #134 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #134 (line in Coconut source)
                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                    _coconut_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)
                x = _coconut_match_set_name_x  #134 (line in Coconut source)
                if (defines)(x, "__toLabelValue__"):  #134 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toLabelValue__"))()  #134 (line in Coconut source)
                else:  #134 (line in Coconut source)
                    _coconut_match_check_0 = False  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 1:  #135 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #135 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #135 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_8[0]  #135 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8[0]  #135 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, PN):  #135 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, PN, 'PN', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                        if (_coconut_match_temp_10 is not None) and ((isinstance)(_coconut_match_temp_8[1], str)):  #135 (line in Coconut source)
                            _coconut_match_set_name_label = _coconut_match_temp_8[1]  #135 (line in Coconut source)
                            if not _coconut_match_kwargs:  #135 (line in Coconut source)
                                _coconut_match_check_0 = True  #135 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #135 (line in Coconut source)
                            _coconut_match_check_0 = None  #135 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, PN, 'PN', 1, ())  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)
                port = _coconut_match_set_name_port  #135 (line in Coconut source)
                label = _coconut_match_set_name_label  #135 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #135 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((PN(_) as port, label `isinstance` str))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)

                return _coconut_tail_call_of(V.RecordLabel)(  #135 (line in Coconut source)
                    [V.LabelledTarget(port, label),])  #136 (line in Coconut source)

        if not _coconut_match_check_0:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #138 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, (list, tuple)):  #138 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #138 (line in Coconut source)
                    if not _coconut_match_kwargs:  #138 (line in Coconut source)
                        _coconut_match_check_0 = True  #138 (line in Coconut source)
            if _coconut_match_check_0:  #138 (line in Coconut source)
                x = _coconut_match_set_name_x  #138 (line in Coconut source)

                if x and (isinstance)(x[0], Html.TextItem):  #140 (line in Coconut source)
                    return _coconut_tail_call_of(V.HtmlLabel)(Html.Text(x))  #139 (line in Coconut source)
                return _coconut_tail_call_of(V.RecordLabel)(x)  #141 (line in Coconut source)

        if not _coconut_match_check_0:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #143 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_match_check_0:  #143 (line in Coconut source)
                x = _coconut_match_set_name_x  #143 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Labellable", x)  #143 (line in Coconut source)



        if not _coconut_match_check_0:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toLabelValue', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #119 (line in Coconut source)




@_coconut_tco  #146 (line in Coconut source)
def toLabel(x: T.Any) -> Attribute:  #146 (line in Coconut source)
    """
    toLabel :: Labellable a => a -> Attribute
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(A.Label)(toLabelValue(x))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLabel)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def textLabel(s: str) -> Attribute:  #153 (line in Coconut source)
    """
    textLabel :: Text -> Attribute
    -- where "\\N" is a node's name, "\\n" and "\\l" and "\\r" begin a new line
    --  after one in the center or on the left or the right, and so on
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(toLabel)(s)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textLabel)  #153 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def xLabel(x: T.Any) -> Attribute:  #162 (line in Coconut source)
    """
    xLabel :: Labellable a => a -> Attribute
    -- a label outside of a node, or near an edge
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(A.XLabel)(toLabelValue(x))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xLabel)  #162 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def xTextLabel(s: str) -> Attribute:  #170 (line in Coconut source)
    """
    xTextLabel :: Text -> Attribute
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(xLabel)(s)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xTextLabel)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def textLabelValue(s: str) -> V.Label:  #177 (line in Coconut source)
    """
    textLabelValue :: Text -> Label
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(V.StrLabel)(s)  #181 (line in Coconut source)


#: forceLabels :: Attribute
#: -- draws xLabels even if they overlap other things
if not TYPE_CHECKING: _coconut_lazy_annotate_def(textLabelValue)  #177 (line in Coconut source)


forceLabels: Attribute = A.ForceLabels(True)  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #186 (line in Coconut source)


# Colors, which can also be names, such as Red, or Data.Colour's:


@_coconut_tco  #192 (line in Coconut source)
def bgColor(c: T.Any) -> Attribute:  #192 (line in Coconut source)
    """
    bgColor :: NamedColor nc => nc -> Attribute
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(A.BgColor)([toWColor(c),])  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bgColor)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def bgColors(c1: T.Any, c2: T.Any) -> Attribute:  #199 (line in Coconut source)
    """
    bgColors :: NamedColor nc => nc -> nc -> Attribute
    -- a gradient (see also gradientAngle)
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(A.BgColor)([toWColor(c1), toWColor(c2)])  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bgColors)  #199 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def fillColor(c: T.Any) -> Attribute:  #207 (line in Coconut source)
    """
    fillColor :: NamedColor nc => nc -> Attribute
    -- of what has the filled style
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(A.FillColor)([toWColor(c),])  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillColor)  #207 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def fillColors(c1: T.Any, c2: T.Any) -> Attribute:  #215 (line in Coconut source)
    """
    fillColors :: NamedColor nc => nc -> nc -> Attribute
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(A.FillColor)([toWColor(c1), toWColor(c2)])  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillColors)  #215 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def fontColor(c: T.Any) -> Attribute:  #222 (line in Coconut source)
    """
    fontColor :: NamedColor nc => nc -> Attribute
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(A.FontColor)(toColor(c))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontColor)  #222 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def penColor(c: T.Any) -> Attribute:  #229 (line in Coconut source)
    """
    penColor :: NamedColor nc => nc -> Attribute
    -- of the line around a cluster
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(A.PenColor)(toColor(c))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(penColor)  #229 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def color(c: T.Any) -> Attribute:  #237 (line in Coconut source)
    """
    color :: NamedColor nc => nc -> Attribute
    -- of lines
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(A.Color)([toWColor(c),])  #242 (line in Coconut source)


# Styles:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(color)  #237 (line in Coconut source)


if TYPE_CHECKING:  #247 (line in Coconut source)
    Style = _coconut.TypeAliasType("Style", 'StyleItem')  # type: _coconut.typing.TypeAlias  #247 (line in Coconut source)
else:  #247 (line in Coconut source)
    Style = _coconut_type_alias('Style', 'StyleItem', _coconut.globals())  #247 (line in Coconut source)



@_coconut_tco  #250 (line in Coconut source)
def style(s: Style) -> Attribute:  #250 (line in Coconut source)
    """
    style :: Style -> Attribute
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(styles)([s,])  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(style)  #250 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def styles(items: _coconut.typing.Sequence[Style]) -> Attribute:  #257 (line in Coconut source)
    """
    styles :: [Style] -> Attribute
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(A.Style)(items)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(styles)  #257 (line in Coconut source)


dashed: Style = SItem(V.Dashed(), [])  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)
dotted: Style = SItem(V.Dotted(), [])  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)
solid: Style = SItem(V.Solid(), [])  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #266 (line in Coconut source)
bold: Style = SItem(V.Bold(), [])  #267 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #267 (line in Coconut source)
invis: Style = SItem(V.Invisible(), [])  #268 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #268 (line in Coconut source)
filled: Style = SItem(V.Filled(), [])  #269 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)
diagonals: Style = SItem(V.Diagonals(), [])  #270 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #270 (line in Coconut source)
striped: Style = SItem(V.Striped(), [])  #271 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #271 (line in Coconut source)
wedged: Style = SItem(V.Wedged(), [])  #272 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #272 (line in Coconut source)
rounded: Style = SItem(V.Rounded(), [])  #273 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #273 (line in Coconut source)
tapered: Style = SItem(V.Tapered(), [])  #274 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #274 (line in Coconut source)
radial: Style = SItem(V.Radial(), [])  #275 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #275 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def penWidth(width: float) -> Attribute:  #278 (line in Coconut source)
    """
    penWidth :: Double -> Attribute
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(A.PenWidth)(width)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(penWidth)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def gradientAngle(angle: int) -> Attribute:  #285 (line in Coconut source)
    """
    gradientAngle :: Int -> Attribute
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(A.GradientAngle)(angle)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gradientAngle)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def shape(s: Shape) -> Attribute:  #292 (line in Coconut source)
    """
    shape :: Shape -> Attribute
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(A.Shape)(s)  #296 (line in Coconut source)


# Arrows:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shape)  #292 (line in Coconut source)


if TYPE_CHECKING:  #301 (line in Coconut source)
    Arrow = _coconut.TypeAliasType("Arrow", 'ArrowType')  # type: _coconut.typing.TypeAlias  #301 (line in Coconut source)
else:  #301 (line in Coconut source)
    Arrow = _coconut_type_alias('Arrow', 'ArrowType', _coconut.globals())  #301 (line in Coconut source)



@_coconut_tco  #304 (line in Coconut source)
def arrowTo(arrow: Arrow) -> Attribute:  #304 (line in Coconut source)
    """
    arrowTo :: Arrow -> Attribute
    -- the arrow of an edge's end
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(A.ArrowHead)(arrow)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowTo)  #304 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def arrowFrom(arrow: Arrow) -> Attribute:  #312 (line in Coconut source)
    """
    arrowFrom :: Arrow -> Attribute
    -- the arrow of an edge's start, if its edgeEnds are Back or Both
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(A.ArrowTail)(arrow)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowFrom)  #312 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def edgeEnds(ends: DirType) -> Attribute:  #320 (line in Coconut source)
    """
    edgeEnds :: DirType -> Attribute
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(A.Dir)(ends)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeEnds)  #320 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def _filled(shape: ArrowShape) -> Arrow:  #327 (line in Coconut source)
    return _coconut_tail_call_of(AType)([(noMods, shape),])  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #327 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def _open(shape: ArrowShape) -> Arrow:  #330 (line in Coconut source)
    return _coconut_tail_call_of(AType)(  #330 (line in Coconut source)
        [(ArrMod(OpenArrow(), BothSides()), shape),])  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #330 (line in Coconut source)


box = _filled(Box())  #335 (line in Coconut source)
crow = _filled(Crow())  #336 (line in Coconut source)
diamond = _filled(Diamond())  #337 (line in Coconut source)
dotArrow = _filled(DotArrow())  #338 (line in Coconut source)
inv = _filled(Inv())  #339 (line in Coconut source)
noArrow = _filled(NoArrow())  #340 (line in Coconut source)
tee = _filled(Tee())  #341 (line in Coconut source)
vee = _filled(Vee())  #342 (line in Coconut source)
oDot = _open(DotArrow())  #343 (line in Coconut source)
oBox = _open(Box())  #344 (line in Coconut source)
oDiamond = _open(Diamond())  #345 (line in Coconut source)
invDot = AType([(noMods, Inv()), (noMods, DotArrow())])  #346 (line in Coconut source)
invODot = AType([(noMods, Inv()), (openMod, DotArrow())])  #347 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def ordering(order: Order) -> Attribute:  #350 (line in Coconut source)
    """
    ordering :: Order -> Attribute
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(A.Ordering)(order)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ordering)  #350 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def rank(tp: RankType) -> Attribute:  #357 (line in Coconut source)
    """
    rank :: RankType -> Attribute
    -- for a subgraph whose nodes should be in the same layer
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(A.Rank)(tp)  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rank)  #357 (line in Coconut source)


__all__ = [  #365 (line in Coconut source)
    "ArrMod",  #366 (line in Coconut source)
    "ArrowShape",  #367 (line in Coconut source)
    "ArrowType",  #368 (line in Coconut source)
    "AType",  #369 (line in Coconut source)
    "Box",  #370 (line in Coconut source)
    "BothSides",  #371 (line in Coconut source)
    "Crow",  #372 (line in Coconut source)
    "Diamond",  #373 (line in Coconut source)
    "DotArrow",  #374 (line in Coconut source)
    "Inv",  #375 (line in Coconut source)
    "NoArrow",  #376 (line in Coconut source)
    "OpenArrow",  #377 (line in Coconut source)
    "Tee",  #378 (line in Coconut source)
    "Vee",  #379 (line in Coconut source)
    "noMods",  #380 (line in Coconut source)
    "normal",  #381 (line in Coconut source)
    "openMod",  #382 (line in Coconut source)
    "Assembly",  #383 (line in Coconut source)
    "Back",  #384 (line in Coconut source)
    "Both",  #385 (line in Coconut source)
    "Box3D",  #386 (line in Coconut source)
    "BoxShape",  #387 (line in Coconut source)
    "CDS",  #388 (line in Coconut source)
    "Circle",  #389 (line in Coconut source)
    "Component",  #390 (line in Coconut source)
    "DiamondShape",  #391 (line in Coconut source)
    "DirType",  #392 (line in Coconut source)
    "DoubleCircle",  #393 (line in Coconut source)
    "DoubleOctagon",  #394 (line in Coconut source)
    "Egg",  #395 (line in Coconut source)
    "Ellipse",  #396 (line in Coconut source)
    "FivePovOverhang",  #397 (line in Coconut source)
    "Folder",  #398 (line in Coconut source)
    "Forward",  #399 (line in Coconut source)
    "Hexagon",  #400 (line in Coconut source)
    "House",  #401 (line in Coconut source)
    "InEdges",  #402 (line in Coconut source)
    "Insulator",  #403 (line in Coconut source)
    "InvHouse",  #404 (line in Coconut source)
    "InvTrapezium",  #405 (line in Coconut source)
    "InvTriangle",  #406 (line in Coconut source)
    "LArrow",  #407 (line in Coconut source)
    "LPromoter",  #408 (line in Coconut source)
    "MaxRank",  #409 (line in Coconut source)
    "MCircle",  #410 (line in Coconut source)
    "MDiamond",  #411 (line in Coconut source)
    "MinRank",  #412 (line in Coconut source)
    "MRecord",  #413 (line in Coconut source)
    "MSquare",  #414 (line in Coconut source)
    "NoDir",  #415 (line in Coconut source)
    "NoOverhang",  #416 (line in Coconut source)
    "Note",  #417 (line in Coconut source)
    "Octagon",  #418 (line in Coconut source)
    "Order",  #419 (line in Coconut source)
    "OutEdges",  #420 (line in Coconut source)
    "Parallelogram",  #421 (line in Coconut source)
    "Pentagon",  #422 (line in Coconut source)
    "PlainText",  #423 (line in Coconut source)
    "PointShape",  #424 (line in Coconut source)
    "Polygon",  #425 (line in Coconut source)
    "PrimerSite",  #426 (line in Coconut source)
    "Promoter",  #427 (line in Coconut source)
    "ProteaseSite",  #428 (line in Coconut source)
    "ProteinStab",  #429 (line in Coconut source)
    "RankType",  #430 (line in Coconut source)
    "RArrow",  #431 (line in Coconut source)
    "Record",  #432 (line in Coconut source)
    "RestrictionSite",  #433 (line in Coconut source)
    "Ribosite",  #434 (line in Coconut source)
    "RNAStab",  #435 (line in Coconut source)
    "RPromoter",  #436 (line in Coconut source)
    "SameRank",  #437 (line in Coconut source)
    "Septagon",  #438 (line in Coconut source)
    "Shape",  #439 (line in Coconut source)
    "Signature",  #440 (line in Coconut source)
    "SinkRank",  #441 (line in Coconut source)
    "SItem",  #442 (line in Coconut source)
    "SourceRank",  #443 (line in Coconut source)
    "Square",  #444 (line in Coconut source)
    "Star",  #445 (line in Coconut source)
    "StyleItem",  #446 (line in Coconut source)
    "Tab",  #447 (line in Coconut source)
    "Terminator",  #448 (line in Coconut source)
    "ThreePovOverhang",  #449 (line in Coconut source)
    "Trapezium",  #450 (line in Coconut source)
    "Triangle",  #451 (line in Coconut source)
    "TripleOctagon",  #452 (line in Coconut source)
    "Underline",  #453 (line in Coconut source)
    "UTR",  #454 (line in Coconut source)
    "toLabelValue",  #455 (line in Coconut source)
    "toLabel",  #456 (line in Coconut source)
    "textLabel",  #457 (line in Coconut source)
    "xLabel",  #458 (line in Coconut source)
    "xTextLabel",  #459 (line in Coconut source)
    "textLabelValue",  #460 (line in Coconut source)
    "forceLabels",  #461 (line in Coconut source)
    "bgColor",  #462 (line in Coconut source)
    "bgColors",  #463 (line in Coconut source)
    "fillColor",  #464 (line in Coconut source)
    "fillColors",  #465 (line in Coconut source)
    "fontColor",  #466 (line in Coconut source)
    "penColor",  #467 (line in Coconut source)
    "color",  #468 (line in Coconut source)
    "Style",  #469 (line in Coconut source)
    "style",  #470 (line in Coconut source)
    "styles",  #471 (line in Coconut source)
    "dashed",  #472 (line in Coconut source)
    "dotted",  #473 (line in Coconut source)
    "solid",  #474 (line in Coconut source)
    "bold",  #475 (line in Coconut source)
    "invis",  #476 (line in Coconut source)
    "filled",  #477 (line in Coconut source)
    "diagonals",  #478 (line in Coconut source)
    "striped",  #479 (line in Coconut source)
    "wedged",  #480 (line in Coconut source)
    "rounded",  #481 (line in Coconut source)
    "tapered",  #482 (line in Coconut source)
    "radial",  #483 (line in Coconut source)
    "penWidth",  #484 (line in Coconut source)
    "gradientAngle",  #485 (line in Coconut source)
    "shape",  #486 (line in Coconut source)
    "Arrow",  #487 (line in Coconut source)
    "arrowTo",  #488 (line in Coconut source)
    "arrowFrom",  #489 (line in Coconut source)
    "edgeEnds",  #490 (line in Coconut source)
    "box",  #491 (line in Coconut source)
    "crow",  #492 (line in Coconut source)
    "diamond",  #493 (line in Coconut source)
    "dotArrow",  #494 (line in Coconut source)
    "inv",  #495 (line in Coconut source)
    "noArrow",  #496 (line in Coconut source)
    "vee",  #497 (line in Coconut source)
    "oDot",  #498 (line in Coconut source)
    "oBox",  #499 (line in Coconut source)
    "oDiamond",  #500 (line in Coconut source)
    "invDot",  #501 (line in Coconut source)
    "invODot",  #502 (line in Coconut source)
    "ordering",  #503 (line in Coconut source)
    "rank"]  #504 (line in Coconut source)
