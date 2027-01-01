#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x17a3b888

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/Diagrams/TwoD/Path/Metafont/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Path.Metafont.Internal (the diagrams-contrib package): John
Hobby's algorithm, from "Smooth, Easy to Compute Interpolating Splines", as The
METAFONTbook has it. It finds the directions of a path at its points, such that
its curvature hardly changes there, by solving linear equations for how far
each segment starts from the straight line to its end.

Angles in the equations are parts of a whole turn.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
import math as _math  #12 (line in Coconut source)

from prelude.Diagrams.Angle import Angle  #14 (line in Coconut source)
from prelude.Diagrams.Angle import rotate  #14 (line in Coconut source)
from prelude.Diagrams.Direction import Direction  #15 (line in Coconut source)
from prelude.Diagrams.Direction import direction  #15 (line in Coconut source)
from prelude.Diagrams.Direction import fromDirection  #15 (line in Coconut source)
from prelude.Diagrams.Located import at  #16 (line in Coconut source)
from prelude.Diagrams.Located import Located  #16 (line in Coconut source)
from prelude.Diagrams.Segment import bezier3  #17 (line in Coconut source)
from prelude.Diagrams.Solve.Tridiagonal import solveCyclicTriDiagonal  #18 (line in Coconut source)
from prelude.Diagrams.Solve.Tridiagonal import solveTriDiagonal  #18 (line in Coconut source)
from prelude.Diagrams.Trail import glueTrail  #19 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #19 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromSegments  #19 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import BasicJoin  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import CJ  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import MetafontSegment  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import MFPath  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import MFPathData  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import MFS  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import PathDir  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import PathDirCurl  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import PathDirDir  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import PJ  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import plainJoin  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import Tension  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import TensionAtLeast  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import TJ  #20 (line in Coconut source)
from prelude.Linear.Affine import P  #36 (line in Coconut source)
from prelude.Linear.Affine import Point  #36 (line in Coconut source)
from prelude.Linear.V2 import V2  #37 (line in Coconut source)


def _offset(s: MetafontSegment) -> V2[float]:  #40 (line in Coconut source)
    return s.x2.unP - s.x1.unP  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_offset)  #40 (line in Coconut source)


def _turn_to(u: V2[float], v: V2[float]) -> float:  #43 (line in Coconut source)
    """How far v is turned left from u, as a part of a turn from -1/2 to 1/2."""  #44 (line in Coconut source)
    return _math.atan2(u.x * v.y - u.y * v.x, u.x * v.x + u.y * v.y) / _math.tau  #45 (line in Coconut source)


# directions that follow from those that are there:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_turn_to)  #43 (line in Coconut source)


def _fill_dirs(path: MFPath) -> _coconut.typing.Sequence[MetafontSegment]:  #51 (line in Coconut source)
    """Copies directions from one side of each point to the other."""  #52 (line in Coconut source)
    ends = list(map(_control_dirs, path.segs))  #53 (line in Coconut source)
    befores = [ends[-1].pj.d2 if path.loop else PathDirCurl(1), *(s.pj.d2 for s in ends)]  #54 (line in Coconut source)
    afters = [*(s.pj.d1 for s in ends), ends[0].pj.d1 if path.loop else PathDirCurl(1)]  #55 (line in Coconut source)
    return [  #56 (line in Coconut source)
        s._replace(  #57 (line in Coconut source)
            pj=PJ(  #58 (line in Coconut source)
                befores[i] if s.pj.d1 is None else s.pj.d1,  #59 (line in Coconut source)
                s.pj.j,  #60 (line in Coconut source)
                afters[i + 1] if s.pj.d2 is None else s.pj.d2))  #61 (line in Coconut source)
        for i, s in enumerate(ends)]  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill_dirs)  #51 (line in Coconut source)


if TYPE_CHECKING:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def _control_dirs(s: MetafontSegment) -> MetafontSegment:  #68 (line in Coconut source)
        """The directions of segments whose control points are known."""  #68 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, MFS, 'MFS', 3)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, PJ, 'PJ', 3)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, CJ, 'CJ', 2)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        if _coconut.isinstance(s, MFS) and _coconut.bool():  #71 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(MFS)(s))[1]  #71 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, PJ)  #71 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(PJ)(_coconut_case_item_0))[1]  #71 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, CJ)  #71 (line in Coconut source)
            p = _coconut.data_fields_tuple(_coconut.fields_of(MFS)(s))[0]  #71 (line in Coconut source)
            u = _coconut.data_fields_tuple(_coconut.fields_of(CJ)(_coconut_case_item_1))[0]  #71 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(CJ)(_coconut_case_item_1))[1]  #71 (line in Coconut source)
            join = _coconut_case_item_1  #71 (line in Coconut source)
            q = _coconut.data_fields_tuple(_coconut.fields_of(MFS)(s))[2]  #71 (line in Coconut source)
            return MFS(  #71 (line in Coconut source)
                p, PJ(_between(p, u), join, _between(v, q)), q)  #72 (line in Coconut source)
        _coconut_case_s_0 = _coconut_sentinel  #74 (line in Coconut source)
        return _coconut_case_s_0  #74 (line in Coconut source)


else:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'MetafontSegment', "return": 'MetafontSegment'})  #68 (line in Coconut source)
    def _control_dirs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)
        """The directions of segments whose control points are known."""  #68 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, MFS if TYPE_CHECKING or _coconut_type(MFS) is _coconut_type else _coconut_checkable(MFS)):  #71 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, MFS, 'MFS', 3)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_1[0]  #71 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[1]  #71 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_1[2]  #71 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, PJ if TYPE_CHECKING or _coconut_type(PJ) is _coconut_type else _coconut_checkable(PJ)):  #71 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, PJ, 'PJ', 3)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #71 (line in Coconut source)
                                _coconut_match_set_name_join = _coconut_match_temp_3[1]  #71 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_temp_3[1]  #71 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_4, CJ if TYPE_CHECKING or _coconut_type(CJ) is _coconut_type else _coconut_checkable(CJ)):  #71 (line in Coconut source)
                                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, CJ, 'CJ', 2)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                                    if _coconut_match_temp_5 is not None:  #71 (line in Coconut source)
                                        _coconut_match_set_name_u = _coconut_match_temp_5[0]  #71 (line in Coconut source)
                                        _coconut_match_set_name_v = _coconut_match_temp_5[1]  #71 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                            _coconut_match_check_0 = True  #71 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #71 (line in Coconut source)
                                        _coconut_match_check_0 = None  #71 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_4, CJ, 'CJ', 2, ())  #71 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #71 (line in Coconut source)
                                _coconut_match_check_0 = None  #71 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_2, PJ, 'PJ', 3, ())  #71 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #71 (line in Coconut source)
                        _coconut_match_check_0 = None  #71 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, MFS, 'MFS', 3, ())  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                p = _coconut_match_set_name_p  #71 (line in Coconut source)
                join = _coconut_match_set_name_join  #71 (line in Coconut source)
                u = _coconut_match_set_name_u  #71 (line in Coconut source)
                v = _coconut_match_set_name_v  #71 (line in Coconut source)
                q = _coconut_match_set_name_q  #71 (line in Coconut source)

                return _coconut_tail_call_of(MFS)(  #71 (line in Coconut source)
                    p, PJ(_between(p, u), join, _between(v, q)), q)  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #74 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_6  #74 (line in Coconut source)
                if not _coconut_match_kwargs:  #74 (line in Coconut source)
                    _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                s = _coconut_match_set_name_s  #74 (line in Coconut source)

                return s  #74 (line in Coconut source)



        if not _coconut_match_check_0:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _control_dirs', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #68 (line in Coconut source)




@_coconut_tco  #77 (line in Coconut source)
def _between(p: Point, q: Point) -> PathDir:  #77 (line in Coconut source)
    if p == q:  #78 (line in Coconut source)
        return _coconut_tail_call_of(PathDirCurl)(1)  #78 (line in Coconut source)
    return _coconut_tail_call_of(PathDirDir)(direction(q.unP - p.unP))  #78 (line in Coconut source)


# solving for the others:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def solve(path: MFPath) -> MFPath:  #84 (line in Coconut source)
    """
    solve :: MFP n -> MFPath (Dir n) (BasicJoin n) n
    -- finds out all of the directions
    """  #88 (line in Coconut source)
    segs = _fill_dirs(path)  #89 (line in Coconut source)
    starts = [i for i, s in enumerate(segs) if s.pj.d1 is not None]  #90 (line in Coconut source)
    if not path.loop:  #91 (line in Coconut source)
        return _coconut_tail_call_of(MFPath)(False, _solve_from(starts, segs))  #92 (line in Coconut source)
    if starts:  #93 (line in Coconut source)
        # (going around from a point whose direction is known)
        k, n = starts[0], len(segs)  #95 (line in Coconut source)
        solved = _solve_from([i - k for i in starts], [*segs[k:], *segs[:k]])  #96 (line in Coconut source)
        return _coconut_tail_call_of(MFPath)(True, [*solved[n - k:], *solved[:n - k]])  #97 (line in Coconut source)
    # the equations need three segments, so shorter paths go around twice
    often = 1 if len(segs) > 2 else 3  #99 (line in Coconut source)
    return _coconut_tail_call_of(MFPath)(True, _solve_loop(list(segs) * often)[:len(segs)])  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solve)  #84 (line in Coconut source)


def _solve_from(  #103 (line in Coconut source)
    starts: T.List[int],  #104 (line in Coconut source)
    segs: _coconut.typing.Sequence[MetafontSegment]  #105 (line in Coconut source)
    ) -> T.List[MetafontSegment]:  #106 (line in Coconut source)
    return [s  #107 (line in Coconut source)
        for i, k in windowsof(2, [*starts, len(segs)])  #108 (line in Coconut source)
        for s in _solve_line(segs[i:k])]  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_solve_from)  #103 (line in Coconut source)


def _solve_loop(segs: _coconut.typing.Sequence[MetafontSegment]) -> T.List[MetafontSegment]:  #113 (line in Coconut source)
    befores = [segs[-1], *segs[:-1]]  #114 (line in Coconut source)
    psis = [_turn_to(_offset(r), _offset(s)) for r, s in zip(befores, segs)]  #115 (line in Coconut source)
    right = [  #116 (line in Coconut source)
        -_b(r) * psi - _d(s) * following  #117 (line in Coconut source)
        for r, s, psi, following in zip(befores, segs, psis, [*psis[1:], psis[0]])]  #118 (line in Coconut source)
    thetas = solveCyclicTriDiagonal(  #120 (line in Coconut source)
        [_a(s) for s in segs[:-1]],  #121 (line in Coconut source)
        [_b(r) + _c(s) for r, s in zip(befores, segs)],  #122 (line in Coconut source)
        [_d(s) for s in segs[:-1]],  #123 (line in Coconut source)
        right,  #124 (line in Coconut source)
        _d(segs[-1]),  #125 (line in Coconut source)
        _a(segs[-1]))  #126 (line in Coconut source)
    phis = [-(psi + theta) for psi, theta in zip(psis, thetas)]  #128 (line in Coconut source)
    return [  #129 (line in Coconut source)
        _with_dirs(s, theta, phi)  #130 (line in Coconut source)
        for s, theta, phi in zip(segs, thetas, [*phis[1:], phis[0]])]  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_solve_loop)  #113 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    def _solve_line(segs: _coconut.typing.Sequence[MetafontSegment]) -> T.List[MetafontSegment]:  #135 (line in Coconut source)
        """Solves for segments where only the first and the last directions are known."""  #135 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, MFS, 'MFS', 3)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, PJ, 'PJ', 3)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, PathDirDir, 'PathDirDir', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, MFS, 'MFS', 3)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, PJ, 'PJ', 3)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, CJ, 'CJ', 2)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, MFS, 'MFS', 3)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, PJ, 'PJ', 3)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, PathDirCurl, 'PathDirCurl', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((segs,)))  #138 (line in Coconut source)
        if _coconut.isinstance(segs, _coconut.abc.Sequence) and not _coconut.isinstance(segs, (_coconut.str, _coconut.bytes)) and _coconut.len(segs) == 1 and _coconut.bool():  #138 (line in Coconut source)
            _coconut_case_item_2 = segs[0]  # pyright: ignore[reportGeneralTypeIssues]  #138 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, MFS)  #138 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(MFS)(_coconut_case_item_2))[1]  #138 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, PJ)  #138 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(PJ)(_coconut_case_item_3))[0]  #138 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, PathDirDir)  #138 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(PJ)(_coconut_case_item_3))[2]  #138 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, PathDirDir)  #138 (line in Coconut source)
            p = _coconut.data_fields_tuple(_coconut.fields_of(MFS)(_coconut_case_item_2))[0]  #138 (line in Coconut source)
            d1 = _coconut.data_fields_tuple(_coconut.fields_of(PathDirDir)(_coconut_case_item_4))[0]  #138 (line in Coconut source)
            join = _coconut.data_fields_tuple(_coconut.fields_of(PJ)(_coconut_case_item_3))[1]  #138 (line in Coconut source)
            d2 = _coconut.data_fields_tuple(_coconut.fields_of(PathDirDir)(_coconut_case_item_5))[0]  #138 (line in Coconut source)
            q = _coconut.data_fields_tuple(_coconut.fields_of(MFS)(_coconut_case_item_2))[2]  #139 (line in Coconut source)
            return [MFS(p, PJ(d1, join, d2), q),]  #139 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((segs,)))  #141 (line in Coconut source)
        if _coconut.isinstance(segs, _coconut.abc.Sequence) and not _coconut.isinstance(segs, (_coconut.str, _coconut.bytes)) and _coconut.len(segs) == 1 and _coconut.bool():  #141 (line in Coconut source)
            _coconut_case_item_6 = segs[0]  # pyright: ignore[reportGeneralTypeIssues]  #141 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, MFS)  #141 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(MFS)(_coconut_case_item_6))[1]  #141 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, PJ)  #141 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(PJ)(_coconut_case_item_7))[1]  #141 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, CJ)  #141 (line in Coconut source)
            _coconut_case_s_1 = _coconut_case_item_6  #141 (line in Coconut source)
            return [_with_dirs(_coconut_case_s_1, 0, 0),]  #141 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((segs,)))  #142 (line in Coconut source)
        if _coconut.isinstance(segs, _coconut.abc.Sequence) and not _coconut.isinstance(segs, (_coconut.str, _coconut.bytes)) and _coconut.len(segs) == 1 and _coconut.bool():  #142 (line in Coconut source)
            _coconut_case_item_9 = segs[0]  # pyright: ignore[reportGeneralTypeIssues]  #142 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, MFS)  #142 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(MFS)(_coconut_case_item_9))[1]  #142 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, PJ)  #142 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(PJ)(_coconut_case_item_10))[0]  #142 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, PathDirCurl)  #142 (line in Coconut source)
            _coconut_case_item_12 = _coconut.data_fields_tuple(_coconut.fields_of(PJ)(_coconut_case_item_10))[2]  #142 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, PathDirCurl)  #142 (line in Coconut source)
            _coconut_case_s_2 = _coconut_case_item_9  #142 (line in Coconut source)
            return [_with_dirs(_coconut_case_s_2, 0, 0),]  #142 (line in Coconut source)
        _coconut_case_segs_0 = _coconut_sentinel  #143 (line in Coconut source)
        psis = [_turn_to(_offset(r), _offset(s)) for r, s in windowsof(2, _coconut_case_segs_0)]  #144 (line in Coconut source)
        d0, c0, r0 = _first_row(_coconut_case_segs_0[0], psis[0] if psis else 0)  #145 (line in Coconut source)
        an, cn, rn = _last_row(_coconut_case_segs_0[-1])  #146 (line in Coconut source)
        thetas = solveTriDiagonal(  #147 (line in Coconut source)
            [*(_a(s) for s in _coconut_case_segs_0[:-1]), an],  #148 (line in Coconut source)
            [c0, *(_b(r) + _c(s) for r, s in windowsof(2, _coconut_case_segs_0)), cn],  #149 (line in Coconut source)
            [d0, *(_d(s) for s in _coconut_case_segs_0[1:])], [  #150 (line in Coconut source)
                r0, *(  #152 (line in Coconut source)
                    -_b(r) * psi - _d(s) * following  #154 (line in Coconut source)
                    for (r, s), psi, following in zip(  #155 (line in Coconut source)
                        windowsof(2, _coconut_case_segs_0), psis, [*psis[1:], 0])),  #156 (line in Coconut source)
                rn])  #159 (line in Coconut source)
        phis = [-(psi + theta) for psi, theta in zip([*psis, 0], thetas[1:])]  #162 (line in Coconut source)
        return [_with_dirs(s, theta, phi) for s, theta, phi in zip(_coconut_case_segs_0, thetas, phis)]  #163 (line in Coconut source)


else:  #135 (line in Coconut source)
    @_coconut_match_params('0 segs', {"segs": '_coconut.typing.Sequence[MetafontSegment]', "return": 'T.List[MetafontSegment]'})  #135 (line in Coconut source)
    def _solve_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """Solves for segments where only the first and the last directions are known."""  #135 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        if not TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_temp_8 = _coconut_sentinel  #135 (line in Coconut source)
        if not _coconut_match_check_1:  #138 (line in Coconut source)
            if not TYPE_CHECKING:  #138 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #138 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #138 (line in Coconut source)
                if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #138 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 1):  #138 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #138 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, MFS if TYPE_CHECKING or _coconut_type(MFS) is _coconut_type else _coconut_checkable(MFS)):  #138 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_10, MFS, 'MFS', 3)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #138 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_7[0]  #138 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_temp_7[1]  #138 (line in Coconut source)
                                _coconut_match_set_name_q = _coconut_match_temp_7[2]  #138 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_11, PJ if TYPE_CHECKING or _coconut_type(PJ) is _coconut_type else _coconut_checkable(PJ)):  #138 (line in Coconut source)
                                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_11, PJ, 'PJ', 3)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                                    if _coconut_match_temp_8 is not None:  #138 (line in Coconut source)
                                        _coconut_match_temp_12 = _coconut_match_temp_8[0]  #138 (line in Coconut source)
                                        _coconut_match_set_name_join = _coconut_match_temp_8[1]  #138 (line in Coconut source)
                                        _coconut_match_temp_13 = _coconut_match_temp_8[2]  #138 (line in Coconut source)
                                        if (_coconut.isinstance(_coconut_match_temp_12, PathDirDir if TYPE_CHECKING or _coconut_type(PathDirDir) is _coconut_type else _coconut_checkable(PathDirDir))) and (_coconut.isinstance(_coconut_match_temp_13, PathDirDir if TYPE_CHECKING or _coconut_type(PathDirDir) is _coconut_type else _coconut_checkable(PathDirDir))):  #138 (line in Coconut source)
                                            _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, PathDirDir, 'PathDirDir', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, PathDirDir, 'PathDirDir', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                                            if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #138 (line in Coconut source)
                                                _coconut_match_set_name_d1 = _coconut_match_temp_14[0]  #138 (line in Coconut source)
                                                _coconut_match_set_name_d2 = _coconut_match_temp_15[0]  #138 (line in Coconut source)
                                                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                                                    _coconut_match_check_1 = True  #138 (line in Coconut source)
                                            elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #138 (line in Coconut source)
                                                _coconut_match_check_1 = None  #138 (line in Coconut source)
                                                _coconut_match_left_out_1 = (_coconut_match_temp_12, PathDirDir, 'PathDirDir', 1, ())  #138 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #138 (line in Coconut source)
                                        _coconut_match_check_1 = None  #138 (line in Coconut source)
                                        _coconut_match_left_out_1 = (_coconut_match_temp_11, PJ, 'PJ', 3, ())  #138 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #138 (line in Coconut source)
                                _coconut_match_check_1 = None  #138 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_10, MFS, 'MFS', 3, ())  #138 (line in Coconut source)
                if _coconut_match_check_1:  #138 (line in Coconut source)
                    p = _coconut_match_set_name_p  #138 (line in Coconut source)
                    d1 = _coconut_match_set_name_d1  #138 (line in Coconut source)
                    join = _coconut_match_set_name_join  #138 (line in Coconut source)
                    d2 = _coconut_match_set_name_d2  #138 (line in Coconut source)
                    q = _coconut_match_set_name_q  #138 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #138 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([MFS(p, PJ(PathDirDir(d1), join, PathDirDir(d2)), q)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #138 (line in Coconut source)

                    return [MFS(p, PJ(d1, join, d2), q),]  #139 (line in Coconut source)

        if not _coconut_match_check_1:  #141 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #141 (line in Coconut source)
                if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #141 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 1):  #141 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_16[0]  #141 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[0]  #141 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_7 is _coconut_match_temp_17 or _coconut.isinstance(_coconut_match_temp_17, MFS if TYPE_CHECKING or _coconut_type(MFS) is _coconut_type else _coconut_checkable(MFS))):  #141 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, MFS, 'MFS', 3) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_17 else _coconut_match_temp_17  # type: _coconut_matched_fields  #141 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #141 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_temp_18[1]  #141 (line in Coconut source)
                                if (not TYPE_CHECKING and _coconut_match_temp_8 is _coconut_match_temp_19 or _coconut.isinstance(_coconut_match_temp_19, PJ if TYPE_CHECKING or _coconut_type(PJ) is _coconut_type else _coconut_checkable(PJ))):  #141 (line in Coconut source)
                                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, PJ, 'PJ', 3) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_19 else _coconut_match_temp_19  # type: _coconut_matched_fields  #141 (line in Coconut source)
                                    if _coconut_match_temp_20 is not None:  #141 (line in Coconut source)
                                        _coconut_match_temp_21 = _coconut_match_temp_20[1]  #141 (line in Coconut source)
                                        if _coconut.isinstance(_coconut_match_temp_21, CJ if TYPE_CHECKING or _coconut_type(CJ) is _coconut_type else _coconut_checkable(CJ)):  #141 (line in Coconut source)
                                            _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, CJ, 'CJ', 2)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                                            if _coconut_match_temp_22 is not None:  #141 (line in Coconut source)
                                                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                                                    _coconut_match_check_1 = True  #141 (line in Coconut source)
                                            elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #141 (line in Coconut source)
                                                _coconut_match_check_1 = None  #141 (line in Coconut source)
                                                _coconut_match_left_out_1 = (_coconut_match_temp_21, CJ, 'CJ', 2, ())  #141 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #141 (line in Coconut source)
                                        _coconut_match_check_1 = None  #141 (line in Coconut source)
                                        _coconut_match_left_out_1 = (_coconut_match_temp_19, PJ, 'PJ', 3, ())  #141 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #141 (line in Coconut source)
                                _coconut_match_check_1 = None  #141 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_17, MFS, 'MFS', 3, ())  #141 (line in Coconut source)
                if _coconut_match_check_1:  #141 (line in Coconut source)
                    s = _coconut_match_set_name_s  #141 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #141 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([MFS(_, PJ(_, CJ(_, _), _), _) as s])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)

                    return [_with_dirs(s, 0, 0),]  #141 (line in Coconut source)

        if not _coconut_match_check_1:  #142 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #142 (line in Coconut source)
                if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #142 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 1):  #142 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_23[0]  #142 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23[0]  #142 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_7 is _coconut_match_temp_24 or _coconut.isinstance(_coconut_match_temp_24, MFS if TYPE_CHECKING or _coconut_type(MFS) is _coconut_type else _coconut_checkable(MFS))):  #142 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, MFS, 'MFS', 3) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_24 else _coconut_match_temp_24  # type: _coconut_matched_fields  #142 (line in Coconut source)
                            if _coconut_match_temp_25 is not None:  #142 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_match_temp_25[1]  #142 (line in Coconut source)
                                if (not TYPE_CHECKING and _coconut_match_temp_8 is _coconut_match_temp_26 or _coconut.isinstance(_coconut_match_temp_26, PJ if TYPE_CHECKING or _coconut_type(PJ) is _coconut_type else _coconut_checkable(PJ))):  #142 (line in Coconut source)
                                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, PJ, 'PJ', 3) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_26 else _coconut_match_temp_26  # type: _coconut_matched_fields  #142 (line in Coconut source)
                                    if _coconut_match_temp_27 is not None:  #142 (line in Coconut source)
                                        _coconut_match_temp_28 = _coconut_match_temp_27[0]  #142 (line in Coconut source)
                                        _coconut_match_temp_29 = _coconut_match_temp_27[2]  #142 (line in Coconut source)
                                        if (_coconut.isinstance(_coconut_match_temp_28, PathDirCurl if TYPE_CHECKING or _coconut_type(PathDirCurl) is _coconut_type else _coconut_checkable(PathDirCurl))) and (_coconut.isinstance(_coconut_match_temp_29, PathDirCurl if TYPE_CHECKING or _coconut_type(PathDirCurl) is _coconut_type else _coconut_checkable(PathDirCurl))):  #142 (line in Coconut source)
                                            _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, PathDirCurl, 'PathDirCurl', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                                            _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, PathDirCurl, 'PathDirCurl', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                                            if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #142 (line in Coconut source)
                                                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                                                    _coconut_match_check_1 = True  #142 (line in Coconut source)
                                            elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #142 (line in Coconut source)
                                                _coconut_match_check_1 = None  #142 (line in Coconut source)
                                                _coconut_match_left_out_1 = (_coconut_match_temp_28, PathDirCurl, 'PathDirCurl', 1, ())  #142 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #142 (line in Coconut source)
                                        _coconut_match_check_1 = None  #142 (line in Coconut source)
                                        _coconut_match_left_out_1 = (_coconut_match_temp_26, PJ, 'PJ', 3, ())  #142 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #142 (line in Coconut source)
                                _coconut_match_check_1 = None  #142 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_24, MFS, 'MFS', 3, ())  #142 (line in Coconut source)
                if _coconut_match_check_1:  #142 (line in Coconut source)
                    s = _coconut_match_set_name_s  #142 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #142 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([MFS(_, PJ(PathDirCurl(_), _, PathDirCurl(_)), _) as s])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #142 (line in Coconut source)

                    return [_with_dirs(s, 0, 0),]  #142 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("segs" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("segs")  #143 (line in Coconut source)
                _coconut_match_set_name_segs = _coconut_match_temp_32  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                segs = _coconut_match_set_name_segs  #143 (line in Coconut source)

                psis = [_turn_to(_offset(r), _offset(s)) for r, s in windowsof(2, segs)]  #144 (line in Coconut source)
                d0, c0, r0 = _first_row(segs[0], psis[0] if psis else 0)  #145 (line in Coconut source)
                an, cn, rn = _last_row(segs[-1])  #146 (line in Coconut source)
                thetas = solveTriDiagonal(  #147 (line in Coconut source)
                    [*(_a(s) for s in segs[:-1]), an],  #148 (line in Coconut source)
                    [c0, *(_b(r) + _c(s) for r, s in windowsof(2, segs)), cn],  #149 (line in Coconut source)
                    [d0, *(_d(s) for s in segs[1:])], [  #150 (line in Coconut source)
                        r0, *(  #152 (line in Coconut source)
                            -_b(r) * psi - _d(s) * following  #154 (line in Coconut source)
                            for (r, s), psi, following in zip(  #155 (line in Coconut source)
                                windowsof(2, segs), psis, [*psis[1:], 0])),  #156 (line in Coconut source)
                        rn])  #159 (line in Coconut source)
                phis = [-(psi + theta) for psi, theta in zip([*psis, 0], thetas[1:])]  #162 (line in Coconut source)
                return [_with_dirs(s, theta, phi) for s, theta, phi in zip(segs, thetas, phis)]  #163 (line in Coconut source)



        if not _coconut_match_check_1:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _solve_line', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #135 (line in Coconut source)




@_coconut_tco  #166 (line in Coconut source)
def _with_dirs(s: MetafontSegment, theta: float, phi: float) -> MetafontSegment:  #166 (line in Coconut source)
    """Turns what's been solved for into directions, where there weren't any."""  #167 (line in Coconut source)
    _coconut_where_along_0 = _offset(s)  #171 (line in Coconut source)


    return _coconut_tail_call_of(s._replace)(  #168 (line in Coconut source)
        pj=PJ(_toward(s.pj.d1, _coconut_where_along_0, theta), s.pj.j, _toward(s.pj.d2, _coconut_where_along_0, -phi)))  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_dirs)  #166 (line in Coconut source)


if TYPE_CHECKING:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    def _toward(d: _coconut.typing.Optional[PathDir], along: V2[float], turns: float) -> Direction:  #174 (line in Coconut source)

        _coconut_case_fields_12 = _coconut_match_fields(None, PathDirDir, 'PathDirDir', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
        if _coconut.isinstance(d, PathDirDir):  #176 (line in Coconut source)
            _coconut_case_d_0 = _coconut.data_fields_tuple(_coconut.fields_of(PathDirDir)(d))[0]  #176 (line in Coconut source)
            return _coconut_case_d_0  #176 (line in Coconut source)
        return direction(rotate(Angle(turns * _math.tau), along))  #177 (line in Coconut source)


# the coefficients of the equations, which have one of these for each of a
#  segment's sides (alpha is for its start, and beta for its end):


else:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    @_coconut_match_params('1 d, along, turns', {"d": '_coconut.typing.Optional[PathDir]', "along": 'V2[float]', "turns": 'float', "return": 'Direction'})  #174 (line in Coconut source)
    def _toward(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        if not _coconut_match_check_2:  #176 (line in Coconut source)
            if _coconut_match_args_len == 3:  #176 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, PathDirDir if TYPE_CHECKING or _coconut_type(PathDirDir) is _coconut_type else _coconut_checkable(PathDirDir)):  #176 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, PathDirDir, 'PathDirDir', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #176 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_34[0]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_2 = True  #176 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #176 (line in Coconut source)
                        _coconut_match_check_2 = None  #176 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_33, PathDirDir, 'PathDirDir', 1, ())  #176 (line in Coconut source)
            if _coconut_match_check_2:  #176 (line in Coconut source)
                d = _coconut_match_set_name_d  #176 (line in Coconut source)

                return d  #176 (line in Coconut source)

        if not _coconut_match_check_2:  #177 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("along" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("turns" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("along")  #177 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("turns")  #177 (line in Coconut source)
                _coconut_match_set_name_along = _coconut_match_temp_35  #177 (line in Coconut source)
                _coconut_match_set_name_turns = _coconut_match_temp_36  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_2 = True  #177 (line in Coconut source)
            if _coconut_match_check_2:  #177 (line in Coconut source)
                along = _coconut_match_set_name_along  #177 (line in Coconut source)
                turns = _coconut_match_set_name_turns  #177 (line in Coconut source)

                return _coconut_tail_call_of(direction)(rotate(Angle(turns * _math.tau), along))  #177 (line in Coconut source)







        if not _coconut_match_check_2:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _toward', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #174 (line in Coconut source)




if TYPE_CHECKING:  #184 (line in Coconut source)
    def _tensions(join: BasicJoin) -> (_coconut.typing.Tuple[float, float]):  #184 (line in Coconut source)

        _coconut_case_fields_13 = _coconut_match_fields(None, TJ, 'TJ', 2)  # type: _coconut_matched_fields  #186 (line in Coconut source)
        if _coconut.isinstance(join, TJ):  #186 (line in Coconut source)
            t1 = _coconut.data_fields_tuple(_coconut.fields_of(TJ)(join))[0]  #186 (line in Coconut source)
            t2 = _coconut.data_fields_tuple(_coconut.fields_of(TJ)(join))[1]  #186 (line in Coconut source)
            return (1 / t1.amount, 1 / t2.amount)  #186 (line in Coconut source)
        return (1, 1)  #187 (line in Coconut source)


else:  #184 (line in Coconut source)
    @_coconut_match_params('1 join', {"join": 'BasicJoin', "return": '(_coconut.typing.Tuple[float, float])'})  #184 (line in Coconut source)
    def _tensions(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        if not _coconut_match_check_3:  #186 (line in Coconut source)
            if _coconut_match_args_len == 1:  #186 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, TJ if TYPE_CHECKING or _coconut_type(TJ) is _coconut_type else _coconut_checkable(TJ)):  #186 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, TJ, 'TJ', 2)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #186 (line in Coconut source)
                        _coconut_match_set_name_t1 = _coconut_match_temp_38[0]  #186 (line in Coconut source)
                        _coconut_match_set_name_t2 = _coconut_match_temp_38[1]  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_3 = True  #186 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #186 (line in Coconut source)
                        _coconut_match_check_3 = None  #186 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_37, TJ, 'TJ', 2, ())  #186 (line in Coconut source)
            if _coconut_match_check_3:  #186 (line in Coconut source)
                t1 = _coconut_match_set_name_t1  #186 (line in Coconut source)
                t2 = _coconut_match_set_name_t2  #186 (line in Coconut source)

                return (1 / t1.amount, 1 / t2.amount)  #186 (line in Coconut source)

        if not _coconut_match_check_3:  #187 (line in Coconut source)
            if _coconut_match_args_len == 1:  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_3 = True  #187 (line in Coconut source)
            if _coconut_match_check_3:  #187 (line in Coconut source)

                return (1, 1)  #187 (line in Coconut source)



        if not _coconut_match_check_3:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tensions', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #184 (line in Coconut source)




def _a(s: MetafontSegment) -> float:  #190 (line in Coconut source)
    _coconut_where_alpha_0, _coconut_where_beta_0 = _tensions(s.pj.j)  #192 (line in Coconut source)


    return _coconut_where_alpha_0 / (_coconut_where_beta_0**2 * _length(s))  #191 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_a)  #190 (line in Coconut source)


def _b(s: MetafontSegment) -> float:  #195 (line in Coconut source)
    _coconut_where_alpha_1, _coconut_where_beta_1 = _tensions(s.pj.j)  #197 (line in Coconut source)


    return (3 - _coconut_where_alpha_1) / (_coconut_where_beta_1**2 * _length(s))  #196 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_b)  #195 (line in Coconut source)


def _c(s: MetafontSegment) -> float:  #200 (line in Coconut source)
    _coconut_where_alpha_2, _coconut_where_beta_2 = _tensions(s.pj.j)  #202 (line in Coconut source)


    return (3 - _coconut_where_beta_2) / (_coconut_where_alpha_2**2 * _length(s))  #201 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_c)  #200 (line in Coconut source)


def _d(s: MetafontSegment) -> float:  #205 (line in Coconut source)
    _coconut_where_alpha_3, _coconut_where_beta_3 = _tensions(s.pj.j)  #207 (line in Coconut source)


    return _coconut_where_beta_3 / (_coconut_where_alpha_3**2 * _length(s))  #206 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_d)  #205 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def _length(s: MetafontSegment) -> float:  #210 (line in Coconut source)
    _coconut_where_along_1 = _offset(s)  #212 (line in Coconut source)


    return _coconut_tail_call_of(_math.hypot)(_coconut_where_along_1.x, _coconut_where_along_1.y)  #211 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_length)  #210 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def _last_row(s: MetafontSegment) -> (_coconut.typing.Tuple[float, float, float]):  #215 (line in Coconut source)
    return _coconut_tail_call_of(_end_row)(s.pj.d2, _offset(s), *_tensions(s.pj.j))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_row)  #215 (line in Coconut source)


def _first_row(s: MetafontSegment, psi: float) -> (_coconut.typing.Tuple[float, float, float]):  #219 (line in Coconut source)
    _coconut_where_alpha_4, _coconut_where_beta_4 = _tensions(s.pj.j)  #221 (line in Coconut source)
    _coconut_where_d_0, _coconut_where_c_0, _coconut_where_r_0 = _end_row(s.pj.d1, _offset(s), _coconut_where_beta_4, _coconut_where_alpha_4)  #222 (line in Coconut source)


    return (_coconut_where_d_0, _coconut_where_c_0, _coconut_where_r_0 if (isinstance)(s.pj.d1, PathDirDir) else -_coconut_where_d_0 * psi)  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_row)  #219 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def _end_row(end: _coconut.typing.Optional[PathDir], along: V2[float], alpha: float, beta: float) -> (_coconut.typing.Tuple[float, float, float]):  #225 (line in Coconut source)
        """The equation for a path's end, which is this side of the segment from alpha to beta."""  #225 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #225 (line in Coconut source)
            if _coconut.isinstance(end, _coconut.unhandled_data_type(PathDirDir, 1)[0] or PathDirDir) or _coconut.isinstance(end, _coconut.unhandled_data_type(PathDirCurl, 1)[0] or PathDirCurl) or end is None:  #225 (line in Coconut source)
                pass  #225 (line in Coconut source)
            else:  #225 (line in Coconut source)
                _coconut.match_must_be_total(end)  #225 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, PathDirDir, 'PathDirDir', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, PathDirCurl, 'PathDirCurl', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        if _coconut.isinstance(end, PathDirDir):  #233 (line in Coconut source)
            d = _coconut.data_fields_tuple(_coconut.fields_of(PathDirDir)(end))[0]  #233 (line in Coconut source)
            return (0, 1, _turn_to(along, fromDirection(d)))  #233 (line in Coconut source)
        if _coconut.isinstance(end, PathDirCurl):  #234 (line in Coconut source)
            g = _coconut.data_fields_tuple(_coconut.fields_of(PathDirCurl)(end))[0]  #234 (line in Coconut source)
            return ((3 - beta) * beta**2 * g / alpha**2 + alpha,  #235 (line in Coconut source)
                beta**3 * g / alpha**2 + 3 - alpha,  #236 (line in Coconut source)
                0)  #237 (line in Coconut source)
        if end is None:  #239 (line in Coconut source)
            return _end_row(PathDirCurl(1), along, alpha, beta)  #239 (line in Coconut source)


        # control points:


        raise _coconut.NotImplementedError  #225 (line in Coconut source)
else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('1 end, along, alpha, beta', {"end": '_coconut.typing.Optional[PathDir]', "along": 'V2[float]', "alpha": 'float', "beta": 'float', "return": '(_coconut.typing.Tuple[float, float, float])'})  #225 (line in Coconut source)
    def _end_row(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
        """The equation for a path's end, which is this side of the segment from alpha to beta."""  #225 (line in Coconut source)
        while True:  #225 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #225 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #225 (line in Coconut source)
            if not _coconut_match_check_4:  #233 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("along" not in _coconut_match_kwargs):  #233 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #233 (line in Coconut source)
                    _coconut_match_set_name_along = _coconut_match_args[1]  #233 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, PathDirDir if TYPE_CHECKING or _coconut_type(PathDirDir) is _coconut_type else _coconut_checkable(PathDirDir)):  #233 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, PathDirDir, 'PathDirDir', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #233 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_40[0]  #233 (line in Coconut source)
                            if not _coconut_match_kwargs:  #233 (line in Coconut source)
                                _coconut_match_check_4 = True  #233 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #233 (line in Coconut source)
                            _coconut_match_check_4 = None  #233 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_39, PathDirDir, 'PathDirDir', 1, ())  #233 (line in Coconut source)
                if _coconut_match_check_4:  #233 (line in Coconut source)
                    d = _coconut_match_set_name_d  #233 (line in Coconut source)
                    along = _coconut_match_set_name_along  #233 (line in Coconut source)

                    return (0, 1, _turn_to(along, fromDirection(d)))  #233 (line in Coconut source)

            if not _coconut_match_check_4:  #234 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("alpha" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("beta" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #234 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("alpha")  #234 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("beta")  #234 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, PathDirCurl if TYPE_CHECKING or _coconut_type(PathDirCurl) is _coconut_type else _coconut_checkable(PathDirCurl)):  #234 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_41, PathDirCurl, 'PathDirCurl', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                        _coconut_match_set_name_alpha = _coconut_match_temp_42  #234 (line in Coconut source)
                        _coconut_match_set_name_beta = _coconut_match_temp_43  #234 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #234 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_44[0]  #234 (line in Coconut source)
                            if not _coconut_match_kwargs:  #234 (line in Coconut source)
                                _coconut_match_check_4 = True  #234 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #234 (line in Coconut source)
                            _coconut_match_check_4 = None  #234 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_41, PathDirCurl, 'PathDirCurl', 1, ())  #234 (line in Coconut source)
                if _coconut_match_check_4:  #234 (line in Coconut source)
                    g = _coconut_match_set_name_g  #234 (line in Coconut source)
                    alpha = _coconut_match_set_name_alpha  #234 (line in Coconut source)
                    beta = _coconut_match_set_name_beta  #234 (line in Coconut source)

                    return ((3 - beta) * beta**2 * g / alpha**2 + alpha,  #235 (line in Coconut source)
                        beta**3 * g / alpha**2 + 3 - alpha,  #236 (line in Coconut source)
                        0)  #237 (line in Coconut source)

            if not _coconut_match_check_4:  #239 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #239 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("along" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("alpha" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("beta" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #239 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("along")  #239 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("alpha")  #239 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("beta")  #239 (line in Coconut source)
                        _coconut_match_set_name_along = _coconut_match_temp_45  #239 (line in Coconut source)
                        _coconut_match_set_name_alpha = _coconut_match_temp_46  #239 (line in Coconut source)
                        _coconut_match_set_name_beta = _coconut_match_temp_47  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_4 = True  #239 (line in Coconut source)
                if _coconut_match_check_4:  #239 (line in Coconut source)
                    along = _coconut_match_set_name_along  #239 (line in Coconut source)
                    alpha = _coconut_match_set_name_alpha  #239 (line in Coconut source)
                    beta = _coconut_match_set_name_beta  #239 (line in Coconut source)

                    try:  #239 (line in Coconut source)
                        _coconut_tre_check_0 = _end_row is _coconut_recursive_func_0  #239 (line in Coconut source)
                    except _coconut.NameError:  #239 (line in Coconut source)
                        _coconut_tre_check_0 = False  #239 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #239 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (PathDirCurl(1), along, alpha, beta,), {}  #239 (line in Coconut source)
                        continue  #239 (line in Coconut source)
                    else:  #239 (line in Coconut source)
                        return _coconut_tail_call_of(_end_row)(PathDirCurl(1), along, alpha, beta)  #239 (line in Coconut source)







            if not _coconut_match_check_4:  #225 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _end_row', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #225 (line in Coconut source)
            return None  #225 (line in Coconut source)

    _coconut_recursive_func_0 = _end_row  #225 (line in Coconut source)



@_coconut_tco  #245 (line in Coconut source)
def computeControls(s: MetafontSegment) -> MetafontSegment:  #245 (line in Coconut source)
    """
    computeControls
        :: MetafontSegment (Dir n) (BasicJoin n) n -> MetafontSegment () (ControlJoin n) n
    """  #249 (line in Coconut source)
    _coconut_case_match_to_0 = s.pj.j  #250 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #251 (line in Coconut source)
    if TYPE_CHECKING:  #251 (line in Coconut source)
        _coconut_match_set_name_t1 = _coconut.unmatched  #251 (line in Coconut source)
        _coconut_match_set_name_t2 = _coconut.unmatched  #251 (line in Coconut source)
        t1 = _coconut.unmatched  #251 (line in Coconut source)
        t2 = _coconut.unmatched  #251 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, TJ if TYPE_CHECKING or _coconut_type(TJ) is _coconut_type else _coconut_checkable(TJ)):  #251 (line in Coconut source)
        _coconut_match_temp_48 = _coconut_match_fields(_coconut_case_match_to_0, TJ, 'TJ', 2)  # type: _coconut_matched_fields  #251 (line in Coconut source)
        if _coconut_match_temp_48 is not None:  #251 (line in Coconut source)
            _coconut_match_set_name_t1 = _coconut_match_temp_48[0]  #251 (line in Coconut source)
            _coconut_match_set_name_t2 = _coconut_match_temp_48[1]  #251 (line in Coconut source)
            _coconut_case_match_check_0 = True  #251 (line in Coconut source)
    if _coconut_case_match_check_0:  #251 (line in Coconut source)
        t1 = _coconut_match_set_name_t1  #251 (line in Coconut source)
        t2 = _coconut_match_set_name_t2  #251 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #251 (line in Coconut source)
        along = _offset(s)  #252 (line in Coconut source)
        theta = _turn_to(fromDirection(s.pj.d1), along) * _math.tau  #253 (line in Coconut source)
        phi = _turn_to(along, fromDirection(s.pj.d2)) * _math.tau  #254 (line in Coconut source)
        va = _velocity(t1, theta, phi)  #255 (line in Coconut source)
        vb = _velocity(t2, phi, theta)  #256 (line in Coconut source)
        return _coconut_tail_call_of(MFS)(  #257 (line in Coconut source)
            s.x1,  #258 (line in Coconut source)
            PJ(  #259 (line in Coconut source)
                None,  #260 (line in Coconut source)
                CJ(  #261 (line in Coconut source)
                    P(s.x1.unP + rotate(Angle(-theta), along) * va),  #262 (line in Coconut source)
                    P(s.x2.unP - rotate(Angle(phi), along) * vb)), None),  #263 (line in Coconut source)
            s.x2)  #267 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #269 (line in Coconut source)
        if TYPE_CHECKING:  #269 (line in Coconut source)
            assert not _coconut.isinstance(s.pj.j, _coconut.unhandled_data_type(TJ, 2)[0] or TJ)  #269 (line in Coconut source)
        return _coconut_tail_call_of(MFS)(s.x1, PJ(None, s.pj.j, None), s.x2)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeControls)  #245 (line in Coconut source)


if TYPE_CHECKING:  #273 (line in Coconut source)
    def _velocity(t: Tension, theta: float, phi: float) -> float:  #273 (line in Coconut source)
        """
    How far a control point is from its end, with the angle of the curve to the
    straight line there, and at the other end.
    """  #273 (line in Coconut source)

        _coconut_case_fields_16 = _coconut_match_fields(None, TensionAtLeast, 'TensionAtLeast', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
        if _coconut.isinstance(t, TensionAtLeast):  #279 (line in Coconut source)
            amount = _coconut.data_fields_tuple(_coconut.fields_of(TensionAtLeast)(t))[0]  #279 (line in Coconut source)
            # a curve that stays inside of the triangle of its tangents has no inflections
            bounded = (  #281 (line in Coconut source)
                _math.sin(theta) * _math.sin(phi) > 0  #282 (line in Coconut source)
                and _math.sin(theta) * _math.sin(theta + phi) > 0)  #283 (line in Coconut source)
            v = _hobby(theta, phi) / amount  #285 (line in Coconut source)
            return min(v, _math.sin(phi) / _math.sin(theta + phi)) if bounded else v  #286 (line in Coconut source)
        return _hobby(theta, phi) / t.amount  #287 (line in Coconut source)


else:  #273 (line in Coconut source)
    @_coconut_match_params('0 t, theta, phi', {"t": 'Tension', "theta": 'float', "phi": 'float', "return": 'float'})  #273 (line in Coconut source)
    def _velocity(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)
        """
    How far a control point is from its end, with the angle of the curve to the
    straight line there, and at the other end.
    """  #273 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #273 (line in Coconut source)
        if not _coconut_match_check_5:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("theta" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("phi" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #279 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("theta")  #279 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("phi")  #279 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, TensionAtLeast if TYPE_CHECKING or _coconut_type(TensionAtLeast) is _coconut_type else _coconut_checkable(TensionAtLeast)):  #279 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_49, TensionAtLeast, 'TensionAtLeast', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
                    _coconut_match_set_name_theta = _coconut_match_temp_50  #279 (line in Coconut source)
                    _coconut_match_set_name_phi = _coconut_match_temp_51  #279 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #279 (line in Coconut source)
                        _coconut_match_set_name_amount = _coconut_match_temp_52[0]  #279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #279 (line in Coconut source)
                            _coconut_match_check_5 = True  #279 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #279 (line in Coconut source)
                        _coconut_match_check_5 = None  #279 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_49, TensionAtLeast, 'TensionAtLeast', 1, ())  #279 (line in Coconut source)
            if _coconut_match_check_5:  #279 (line in Coconut source)
                amount = _coconut_match_set_name_amount  #279 (line in Coconut source)
                theta = _coconut_match_set_name_theta  #279 (line in Coconut source)
                phi = _coconut_match_set_name_phi  #279 (line in Coconut source)

                bounded = (  #281 (line in Coconut source)
                    _math.sin(theta) * _math.sin(phi) > 0  #282 (line in Coconut source)
                    and _math.sin(theta) * _math.sin(theta + phi) > 0)  #283 (line in Coconut source)
                v = _hobby(theta, phi) / amount  #285 (line in Coconut source)
                return min(v, _math.sin(phi) / _math.sin(theta + phi)) if bounded else v  #286 (line in Coconut source)

        if not _coconut_match_check_5:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #287 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("theta" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("phi" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #287 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("theta")  #287 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("phi")  #287 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_53  #287 (line in Coconut source)
                _coconut_match_set_name_theta = _coconut_match_temp_54  #287 (line in Coconut source)
                _coconut_match_set_name_phi = _coconut_match_temp_55  #287 (line in Coconut source)
                if not _coconut_match_kwargs:  #287 (line in Coconut source)
                    _coconut_match_check_5 = True  #287 (line in Coconut source)
            if _coconut_match_check_5:  #287 (line in Coconut source)
                t = _coconut_match_set_name_t  #287 (line in Coconut source)
                theta = _coconut_match_set_name_theta  #287 (line in Coconut source)
                phi = _coconut_match_set_name_phi  #287 (line in Coconut source)

                return _hobby(theta, phi) / t.amount  #287 (line in Coconut source)



        if not _coconut_match_check_5:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _velocity', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #273 (line in Coconut source)




def _hobby(theta: float, phi: float) -> float:  #290 (line in Coconut source)
    return (  #292 (line in Coconut source)
        2  #291 (line in Coconut source)
        + _math.sqrt(2)  #292 (line in Coconut source)
        * (_math.sin(theta) - _math.sin(phi) / 16)  #293 (line in Coconut source)
        * (_math.sin(phi) - _math.sin(theta) / 16)  #294 (line in Coconut source)
        * (_math.cos(theta) - _math.cos(phi))  #295 (line in Coconut source)
        ) / (  #296 (line in Coconut source)
        3  #297 (line in Coconut source)
        * (  #298 (line in Coconut source)
            1  #299 (line in Coconut source)
            + (_math.sqrt(5) - 1) / 2 * _math.cos(theta)  #300 (line in Coconut source)
            + (3 - _math.sqrt(5)) / 2 * _math.cos(phi)))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hobby)  #290 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def locatedTrail(path: MFPath) -> Located[Trail]:  #306 (line in Coconut source)
    """
    locatedTrail :: MFPath () (ControlJoin n) n -> Located (Trail V2 n)
    """  #309 (line in Coconut source)
    line = trailFromSegments(  #310 (line in Coconut source)
        (bezier3(s.pj.j.c1.unP - s.x1.unP, s.pj.j.c2.unP - s.x1.unP, _offset(s))  #311 (line in Coconut source)
        for s in path.segs))  #312 (line in Coconut source)
    return _coconut_tail_call_of(at)(glueTrail(line) if path.loop else line, path.segs[0].x1)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(locatedTrail)  #306 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def mfPathToSegments(path: MFPathData) -> MFPath:  #317 (line in Coconut source)
    """
    mfPathToSegments :: MFPathData P n -> MFP n
    """  #320 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[T.Any]  #321 (line in Coconut source)
    parts = T.cast(_coconut.Annotated['_coconut.typing.Sequence[T.Any]', _coconut_type_expr_0], path.parts)  #321 (line in Coconut source)
    points, joins = parts[::2], parts[1::2]  #322 (line in Coconut source)
    loop = points[-1] is None  #323 (line in Coconut source)
    return _coconut_tail_call_of(MFPath)(  #324 (line in Coconut source)
        loop, [  #325 (line in Coconut source)
            MFS(p, pj._replace(j=plainJoin if pj.j is None else pj.j), q)  #327 (line in Coconut source)
            for p, pj, q in zip(  #328 (line in Coconut source)
                points, joins, (*points[1:-1], points[0 if loop else -1]))])  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mfPathToSegments)  #317 (line in Coconut source)


__all__ = [  #335 (line in Coconut source)
    "computeControls",  #336 (line in Coconut source)
    "locatedTrail",  #337 (line in Coconut source)
    "mfPathToSegments",  #338 (line in Coconut source)
    "solve"]  #339 (line in Coconut source)
