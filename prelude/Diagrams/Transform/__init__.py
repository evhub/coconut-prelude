#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x90ee3375

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Diagrams/Transform/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Transform (the diagrams-lib package): affine transformations, and
moving things' origins.

    d |> translate$(V2(1, 0)) |> scale$(2)
    underT(alignL, rotation(quarterTurn))(d)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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




from prelude.Control.Lens.Iso import Iso  #10 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #10 (line in Coconut source)
from prelude.Linear.Affine import P  #11 (line in Coconut source)
from prelude.Linear.Affine import Point  #11 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import identity  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import fromLinear  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import determinant  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import inv  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transp  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transl  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import dropTransl  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import apply  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import papply  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import onBasis  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import matrixHomRep  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import isReflection  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import avgScale  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transform  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import TransInv  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import translation  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import translate  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scaling  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scale  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import conjugate  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import underT  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveOriginTo  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveOriginBy  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveTo  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import place  # NOQA (re-exported)  #37 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def transformed(t: Transformation) -> Iso:  #45 (line in Coconut source)
    """
    transformed :: Transformation v n -> Iso a b a b
    -- over(transformed(t), f, x) is f, as if x were transformed by the inverse of t
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(iso)(_coconut_partial(transform, inv(t)), _coconut_partial(transform, t))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformed)  #45 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def translated(v: Vector) -> Iso:  #53 (line in Coconut source)
    """
    translated :: v n -> Iso a b a b
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(transformed)(translation(v))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translated)  #53 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def movedTo(p: Point) -> Iso:  #60 (line in Coconut source)
    """
    movedTo :: Point v n -> Iso a b a b
    -- by moving p to the origin, and back
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(iso)(_coconut_partial(moveTo, P(-p.unP)), _coconut_partial(moveTo, p))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(movedTo)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def movedFrom(p: Point) -> Iso:  #68 (line in Coconut source)
    """
    movedFrom :: Point v n -> Iso a b a b
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(movedTo)(P(-p.unP))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(movedFrom)  #68 (line in Coconut source)


__all__ = [  #75 (line in Coconut source)
    "transformed",  #76 (line in Coconut source)
    "translated",  #77 (line in Coconut source)
    "movedTo",  #78 (line in Coconut source)
    "movedFrom",  #79 (line in Coconut source)
    "Vector",  #80 (line in Coconut source)
    "Transformation",  #81 (line in Coconut source)
    "identity",  #82 (line in Coconut source)
    "fromLinear",  #83 (line in Coconut source)
    "determinant",  #84 (line in Coconut source)
    "inv",  #85 (line in Coconut source)
    "transp",  #86 (line in Coconut source)
    "transl",  #87 (line in Coconut source)
    "dropTransl",  #88 (line in Coconut source)
    "apply",  #89 (line in Coconut source)
    "papply",  #90 (line in Coconut source)
    "onBasis",  #91 (line in Coconut source)
    "matrixHomRep",  #92 (line in Coconut source)
    "isReflection",  #93 (line in Coconut source)
    "avgScale",  #94 (line in Coconut source)
    "transform",  #95 (line in Coconut source)
    "TransInv",  #96 (line in Coconut source)
    "translation",  #97 (line in Coconut source)
    "translate",  #98 (line in Coconut source)
    "scaling",  #99 (line in Coconut source)
    "scale",  #100 (line in Coconut source)
    "conjugate",  #101 (line in Coconut source)
    "underT",  #102 (line in Coconut source)
    "moveOriginTo",  #103 (line in Coconut source)
    "moveOriginBy",  #104 (line in Coconut source)
    "moveTo",  #105 (line in Coconut source)
    "place"]  #106 (line in Coconut source)
