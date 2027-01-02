#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x911ac64e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Diagrams/TwoD/Layout/CirclePacking.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Layout.CirclePacking (the diagrams-contrib package): diagrams
packed together closely, as if each was a circle.

    renderCirclePacking(circleRadius, [circle(r / 10) for r in range(1, 20)])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import math as _math  #8 (line in Coconut source)

from prelude.base.types import error  #10 (line in Coconut source)
from prelude.Diagrams.Angle import Angle  #11 (line in Coconut source)
from prelude.Diagrams.Combinators import position  #12 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import envelopeS  #13 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #14 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import angleV  #15 (line in Coconut source)
from prelude.Linear.Affine import P  #16 (line in Coconut source)
from prelude.Linear.V2 import V2  #17 (line in Coconut source)
from prelude.Optimisation.CirclePacking import packCircles  #18 (line in Coconut source)


#: type RadiusFunction b m = QDiagram b V2 (N b) m -> Double
if TYPE_CHECKING:  #22 (line in Coconut source)
    RadiusFunction = _coconut.TypeAliasType("RadiusFunction", '_coconut.typing.Callable[[QDiagram], float]')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    RadiusFunction = _coconut_type_alias('RadiusFunction', '_coconut.typing.Callable[[QDiagram], float]', _coconut.globals())  #22 (line in Coconut source)



@_coconut_tco  #25 (line in Coconut source)
def renderCirclePacking(radius: RadiusFunction, ds: _coconut.typing.Iterable[QDiagram]) -> QDiagram:  #25 (line in Coconut source)
    """
    renderCirclePacking :: RadiusFunction b m -> [QDiagram b V2 (N b) m] -> QDiagram b V2 (N b) m
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(createCirclePacking)(radius, ident, ds)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderCirclePacking)  #25 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #32 (line in Coconut source)

@_coconut_tco  #39 (line in Coconut source)
def createCirclePacking(  #32 (line in Coconut source)
    radius: _coconut.typing.Callable[[_coconut_typevar_A_0], float],  #33 (line in Coconut source)
    draw: _coconut.typing.Callable[[_coconut_typevar_A_0], QDiagram],  #34 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_A_0]  #35 (line in Coconut source)
    ) -> QDiagram:  #36 (line in Coconut source)
    """
    createCirclePacking :: (a -> Double) -> (a -> QDiagram b V2 (N b) m) -> [a] -> QDiagram b V2 (N b) m
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(position)([(P(V2(*place)), draw(x)) for x, place in packCircles(radius, xs)])  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createCirclePacking)  #32 (line in Coconut source)


def approxRadius(n: int) -> RadiusFunction:  #43 (line in Coconut source)
    """
    approxRadius :: Int -> RadiusFunction b m
    -- a radius that's enough for anything in a regular polygon with n sides
    --  around the diagram, which is more exact if there are more of them
    """  #48 (line in Coconut source)
    if n < 3:  #49 (line in Coconut source)
        error("circleRadius: n needs to be at least 3")  #50 (line in Coconut source)
    half = _math.pi / (2 * n)  #51 (line in Coconut source)
    return lambda d: (  #52 (line in Coconut source)
        _math.tan(half)  #53 (line in Coconut source)
        / _math.sin(half)  #54 (line in Coconut source)
        * max(  #55 (line in Coconut source)
            (envelopeS(angleV(Angle((i + 0.5) / n * _math.tau)), d)  #56 (line in Coconut source)
            for i in range(1, n + 1))))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(approxRadius)  #43 (line in Coconut source)


def circleRadius(d: QDiagram) -> float:  #62 (line in Coconut source)
    """
    circleRadius :: RadiusFunction b m
    -- of a circle whose middle is at the origin
    """  #66 (line in Coconut source)
    return max((envelopeS(v, d) for v in (V2(1, 0), V2(0, 1), V2(-1, 0), V2(0, -1))))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circleRadius)  #62 (line in Coconut source)


__all__ = [  #70 (line in Coconut source)
    "renderCirclePacking",  #71 (line in Coconut source)
    "createCirclePacking",  #72 (line in Coconut source)
    "RadiusFunction",  #73 (line in Coconut source)
    "approxRadius",  #74 (line in Coconut source)
    "circleRadius"]  #75 (line in Coconut source)
