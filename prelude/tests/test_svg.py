#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x364667c5

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_svg.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Graphics.Svg."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



from prelude.base.operators import _coconut_op_U3c_U3e  #3 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.Svg")  # NOQA  #4 (line in Coconut source)
from prelude.Graphics.Svg import *  # NOQA  #4 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA  #4 (line in Coconut source)
from prelude.Graphics.Svg import _coconut_op_U3c_U3c_U2d  #5 (line in Coconut source)
from prelude.Graphics.Svg import _coconut_op_U2d_U3e_U3e  #5 (line in Coconut source)
from prelude.Graphics.Svg.Core import renderToFile  #6 (line in Coconut source)
from prelude.System.IO.Unsafe import unsafePerformIO  #7 (line in Coconut source)


def test_elements() -> None:  #10 (line in Coconut source)
    assert (  #11 (line in Coconut source)
        renderText(circle_([(_coconut_op_U3c_U3c_U2d)(R_, 10), (_coconut_op_U2d_U3e_U3e)("red", Fill_)]))  #12 (line in Coconut source)
        == '<circle r="10" fill="red"/>')  #13 (line in Coconut source)
    assert (  #15 (line in Coconut source)
        renderText(g_([], "1 < 2", rect_([(_coconut_op_U3c_U3c_U2d)(Width_, 1.5),])))  #16 (line in Coconut source)
        == '<g>1 &lt; 2<rect width="1.5000"/></g>')  #17 (line in Coconut source)
    assert str(g_([(_coconut_op_U3c_U3c_U2d)(Class_, 'a"b'),], "")) == '<g class="a&quot;b"></g>'  #19 (line in Coconut source)
    assert (  #20 (line in Coconut source)
        renderText((_coconut_op_U3c_U3e)(a_([(_coconut_op_U3c_U3c_U2d)(XlinkHref_, "#x"),], "x"), toElement("y")))  #21 (line in Coconut source)
        == '<a xlink:href="#x">x</a>y')  #22 (line in Coconut source)
    assert (  #24 (line in Coconut source)
        renderText(makeElement("g", "x")) == "<g>x</g>"  #25 (line in Coconut source)
        and renderText(makeElementNoEnd("g")) == "<g/>")  #26 (line in Coconut source)
    assert renderBS(toElement("é")) == "é".encode()  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_elements)  #10 (line in Coconut source)


def test_with() -> None:  #31 (line in Coconut source)
    two = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(circle_([(_coconut_op_U3c_U3c_U2d)(Id_, "a"),]), circle_()), toElement("x"))  #32 (line in Coconut source)
    assert renderText(with_(two, [(_coconut_op_U3c_U3c_U2d)(Class_, "c"), (_coconut_op_U3c_U3c_U2d)(Id_, "b")])) == (  #33 (line in Coconut source)
        '<circle class="c" id="ba"/><circle class="c" id="b"/>x')  #34 (line in Coconut source)
    assert renderText(circle_([Hidden, Hidden])) == "<circle hidden/>"  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_with)  #31 (line in Coconut source)


Hidden = makeAttribute("hidden", "")  #39 (line in Coconut source)


def test_documents(tmp_path) -> None:  #42 (line in Coconut source)
    document = (_coconut_op_U3c_U3e)(doctype, svg11_(defs_([], ""), g_([], text_([], "hi"))))  #43 (line in Coconut source)
    text = renderText(document)  #44 (line in Coconut source)
    assert (  #45 (line in Coconut source)
        text.startswith("<?xml version") and 'xmlns="http://www.w3.org/2000/svg"' in text)  #46 (line in Coconut source)
    pretty = prettyText(document)  #48 (line in Coconut source)
    assert pretty.endswith("""
  <defs>
  </defs>
  <g>
    <text>hi
    </text>
  </g>
</svg>""")  #56 (line in Coconut source)
    unsafePerformIO(renderToFile(str(tmp_path / "x.svg"), document))  #57 (line in Coconut source)
    assert (tmp_path / "x.svg").read_text() == text  #58 (line in Coconut source)
    deep = reduce(lambda x, _: g_([], x), range(5000), toElement(""))  #59 (line in Coconut source)
    assert renderText(deep) == "<g>" * 5000 + "</g>" * 5000  #60 (line in Coconut source)
    wide = reduce(lambda x, _: (_coconut_op_U3c_U3e)(x, circle_()), range(5000), Element.__mempty__())  #61 (line in Coconut source)
    assert renderText(wide) == "<circle/>" * 5000  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_documents)  #42 (line in Coconut source)


def test_paths() -> None:  #65 (line in Coconut source)
    assert mA(0, 1) + lR(2, 3.5) + z == "M 0.0000,1.0000 l 2.0000,3.5000 Z"  #66 (line in Coconut source)
    assert cR(1, 2, 3, 4, 5, 6) == "c 1.0000,2.0000 3.0000,4.0000 5.0000 6.0000"  #67 (line in Coconut source)
    assert rotateAround(90, 1, 2) == "rotate(90.0000,1.0000,2.0000)"  #68 (line in Coconut source)
    assert (  #69 (line in Coconut source)
        matrix(1, 0, 0, 1, 2, 3) == "matrix(1.0000,0.0000,0.0000,1.0000,2.0000,3.0000)")  #70 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_paths)  #65 (line in Coconut source)
