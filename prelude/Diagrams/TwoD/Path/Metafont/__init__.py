#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe64d34ad

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Diagrams/TwoD/Path/Metafont/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Path.Metafont (the diagrams-contrib package): curves as Donald
Knuth's METAFONT (and TikZ) finds them, which go smoothly through points, and
are told only what matters: some directions, how tight they are, or control
points.

    from prelude.Diagrams.TwoD.Path.Metafont import operator .-, operator -., operator .--.

    metafont(p .- leaving(unitX) -. q .--. r .- tension(1.5) -. endpt(s))
    metafont(p .--. q .--. r .--. cyclePath)
    fromString("(0,0){1,0}..(1,2)..tension 1.5..(3,0)..cycle")

Between two points, .--. is METAFONT's "..", and what's between .- and -. can
be tension, tensions, or controls, along with leaving and arriving, put
together with <>. In a string, "--" is a straight line, "---" almost one that
joins smoothly, and "..." a curve without inflections.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

from prelude.base.types import Either  #21 (line in Coconut source)
from prelude.base.types import Left  #21 (line in Coconut source)
from prelude.base.types import Right  #21 (line in Coconut source)
from prelude.Data.Either import partitionEithers  #22 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #23 (line in Coconut source)
from prelude.Diagrams.Direction import direction  #24 (line in Coconut source)
from prelude.Diagrams.TrailLike import trailLike  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Combinators import arriving  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Combinators import controls  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Combinators import cyclePath  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Combinators import endpt  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Combinators import leaving  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Combinators import simpleJoin  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Combinators import tension  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Combinators import tensions  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Combinators import _coconut_op_U2e_U2d  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Combinators import _coconut_op_U2d_U2e  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Combinators import _coconut_op_U2e_U2d_U2d_U2e  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Internal import computeControls  #39 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Internal import locatedTrail  #39 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Internal import mfPathToSegments  #39 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Internal import solve  #39 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Parser import metafontParser  #45 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import MFPath  #46 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import MFPathData  #46 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import MFS  #46 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import PathDirDir  #46 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import PJ  #46 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import plainJoin  #46 (line in Coconut source)
from prelude.Linear.Affine import Point  #54 (line in Coconut source)
from prelude.Text.Parsec import parse  #55 (line in Coconut source)
from prelude.Text.Parsec import ParseError  #55 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def fromString(s: str) -> Either[ParseError, QDiagram]:  #58 (line in Coconut source)
    """
    fromString :: TrailLike t => Text -> Either ParseError t
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(parse(metafontParser, "", s).__fmap__)(fromPath)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromString)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def fromStrings(ss: _coconut.typing.Iterable[str]) -> Either[T.List[ParseError], T.List[QDiagram]]:  #65 (line in Coconut source)
    """
    fromStrings :: TrailLike t => [Text] -> Either [ParseError] [t]
    """  #68 (line in Coconut source)
    errors, paths = partitionEithers([fromString(s) for s in ss])  #69 (line in Coconut source)
    if errors:  #70 (line in Coconut source)
        return _coconut_tail_call_of(Left)(list(errors))  #70 (line in Coconut source)
    return _coconut_tail_call_of(Right)(list(paths))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromStrings)  #65 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def fromPath(path: MFPath) -> QDiagram:  #73 (line in Coconut source)
    """
    fromPath :: TrailLike t => MFP n -> t
    """  #76 (line in Coconut source)
    _coconut_where_solved_0 = solve(path)  #82 (line in Coconut source)


    return _coconut_tail_call_of(trailLike)(  #77 (line in Coconut source)
        locatedTrail(  #78 (line in Coconut source)
            _coconut_where_solved_0._replace(segs=[computeControls(s) for s in _coconut_where_solved_0.segs])))  #79 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPath)  #73 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def flex(ps: _coconut.typing.Sequence[Point]) -> QDiagram:  #85 (line in Coconut source)
    """
    flex :: TrailLike t => [P2 n] -> t
    -- a curve through points which goes from the first to the last, in whose
    --  direction it goes at all of the others
    """  #90 (line in Coconut source)
    along = PathDirDir(direction(ps[-1].unP - ps[0].unP))  #91 (line in Coconut source)
    return _coconut_tail_call_of(fromPath)(  #92 (line in Coconut source)
        MFPath(  #93 (line in Coconut source)
            False, [  #94 (line in Coconut source)
                MFS(p, PJ(along if i else None, plainJoin, None), q)  #96 (line in Coconut source)
                for i, (p, q) in enumerate(windowsof(2, ps))]))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flex)  #85 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def metafont(path: MFPathData) -> QDiagram:  #103 (line in Coconut source)
    """
    metafont :: TrailLike t => MFPathData P n -> t
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(fromPath)(mfPathToSegments(path))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metafont)  #103 (line in Coconut source)


__all__ = [  #110 (line in Coconut source)
    "metafont",  #111 (line in Coconut source)
    "fromString",  #112 (line in Coconut source)
    "fromStrings",  #113 (line in Coconut source)
    "fromPath",  #114 (line in Coconut source)
    "flex",  #115 (line in Coconut source)
    "metafontParser", "_coconut_op_U2e_U2d", "_coconut_op_U2d_U2e", "_coconut_op_U2e_U2d_U2d_U2e",  #116 (line in Coconut source)
    "endpt",  #120 (line in Coconut source)
    "cyclePath",  #121 (line in Coconut source)
    "simpleJoin",  #122 (line in Coconut source)
    "tension",  #123 (line in Coconut source)
    "tensions",  #124 (line in Coconut source)
    "controls",  #125 (line in Coconut source)
    "leaving",  #126 (line in Coconut source)
    "arriving"]  #127 (line in Coconut source)
