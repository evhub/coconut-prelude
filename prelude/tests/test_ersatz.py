#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe7b37dd2

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_ersatz.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Ersatz: solving SAT problems, with solvers of the prelude's own.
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



import random  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from builtins import all as every  #7 (line in Coconut source)
from builtins import any as some  #7 (line in Coconut source)

from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.foldable import mapM_  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #15 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #16 (line in Coconut source)
from prelude.Control.Monad.State import State  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #18 (line in Coconut source)
from prelude.Data.Array import elems as array_elems  #19 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Ersatz")  # NOQA (all of it is tested)  #20 (line in Coconut source)
from prelude.Ersatz import *  # NOQA (all of it is tested)  #20 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #20 (line in Coconut source)
from prelude.Ersatz import _coconut_op_U26_U26  #21 (line in Coconut source)
from prelude.Ersatz import _coconut_op_U7c_U7c  #21 (line in Coconut source)
from prelude.Ersatz import _coconut_op_U3d_U3d_U3e  #21 (line in Coconut source)
from prelude.Ersatz import _coconut_op_U3d_U3d_U3d  #21 (line in Coconut source)
from prelude.Ersatz import _coconut_op_U2f_U3d_U3d  #21 (line in Coconut source)
from prelude.Ersatz import _coconut_op_U3c_U3f  #21 (line in Coconut source)
from prelude.Ersatz import _coconut_op_U3c_U3d_U3f  #21 (line in Coconut source)
from prelude.Ersatz import _coconut_op_U3e_U3d_U3f  #21 (line in Coconut source)
from prelude.Ersatz import _coconut_op_U3e_U3f  #21 (line in Coconut source)
from prelude.Ersatz.BitChar import BitChar  #32 (line in Coconut source)
from prelude.Ersatz.Counting import atleast  #33 (line in Coconut source)
from prelude.Ersatz.Counting import atmost  #33 (line in Coconut source)
from prelude.Ersatz.Counting import exactly  #33 (line in Coconut source)
from prelude.Ersatz.Internal.Formula import Clause  #34 (line in Coconut source)
from prelude.Ersatz.Internal.Formula import formulaFAC  #34 (line in Coconut source)
from prelude.Ersatz.Internal.Formula import formulaFAS  #34 (line in Coconut source)
from prelude.Ersatz.Internal.Formula import formulaOr  #34 (line in Coconut source)
from prelude.Ersatz.Internal.Formula import formulaNot  #34 (line in Coconut source)
from prelude.Ersatz.Internal.Literal import Literal  #41 (line in Coconut source)
from prelude.Ersatz.Solver.CDCL import solveClauses  #42 (line in Coconut source)
from prelude.Ersatz.Solver.Common import NoSolvers  #43 (line in Coconut source)
from prelude.Ersatz.Solver.Common import parseSolution5  #43 (line in Coconut source)
from prelude.Ersatz.Solver.Common import trySolvers  #43 (line in Coconut source)
import prelude.Ersatz.Relation as R  #44 (line in Coconut source)
from prelude.tests.helpers import needs_sh  #45 (line in Coconut source)
from prelude.tests.helpers import raised  #45 (line in Coconut source)


def solved(m: T.Any, solver: Solver=cdcl) -> T.Any:  #48 (line in Coconut source)
    """A problem's decoded result, or None if there's no solution."""  #49 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(solveWith(solver, m))  #50 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #51 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #51 (line in Coconut source)
        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #51 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #51 (line in Coconut source)
            _coconut_match_set_name_result = _coconut.unmatched  #51 (line in Coconut source)
            result = _coconut.unmatched  #51 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #51 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #51 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0[1]  #51 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_0, Satisfied if TYPE_CHECKING or _coconut_type(Satisfied) is _coconut_type else _coconut_checkable(Satisfied))) and (_coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #51 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Satisfied, 'Satisfied', 0)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #51 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_3[0]  #51 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #51 (line in Coconut source)
        if _coconut_case_match_check_0:  #51 (line in Coconut source)
            result = _coconut_match_set_name_result  #51 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #51 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Satisfied(), Just(result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #51 (line in Coconut source)
        return result  #51 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #52 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #52 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #52 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #52 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0[0]  #52 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_0[1]  #52 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_4, Unsatisfied if TYPE_CHECKING or _coconut_type(Unsatisfied) is _coconut_type else _coconut_checkable(Unsatisfied))) and (_coconut.isinstance(_coconut_match_temp_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #52 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Unsatisfied, 'Unsatisfied', 0)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #52 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #52 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Unsatisfied(), Nothing())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #52 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #52 (line in Coconut source)
            return None  #52 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #50 (line in Coconut source)
        if TYPE_CHECKING:  #50 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #50 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #50 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_0[0]  #50 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut_case_match_to_0[1]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Satisfied, 0)[0] or Satisfied) and _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Unsatisfied, 0)[0] or Unsatisfied):  #50 (line in Coconut source)
                    _coconut.match_already_handled()  #50 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Satisfied, 0)[0] or Satisfied):  #50 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #50 (line in Coconut source)
                        _coconut.match_already_handled()  #50 (line in Coconut source)
                    else:  #50 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #50 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #50 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Unsatisfied, 0)[0] or Unsatisfied):  #50 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #50 (line in Coconut source)
                        _coconut.match_already_handled()  #50 (line in Coconut source)
                    else:  #50 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #50 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #50 (line in Coconut source)
                else:  #50 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #50 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #50 (line in Coconut source)
            else:  #50 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #50 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #50 (line in Coconut source)

    raise _coconut_MatchError('match unIO(solveWith(solver, m)):', _coconut_case_match_to_0)  #50 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(solved)  #48 (line in Coconut source)


def holds(x: Bit) -> bool:  #55 (line in Coconut source)
    """Whether a formula without variables is true."""  #56 (line in Coconut source)
    return solved(assert_(x)) is not None  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holds)  #55 (line in Coconut source)


@do  #60 (line in Coconut source)
@_coconut_lazy_annotated  #61 (line in Coconut source)
async def constrained(tp: T.Any, pred: _coconut.typing.Callable[[T.Any], Bit]) -> State[SAT, T.Any]:  #61 (line in Coconut source)
    x = await exists(tp)  #62 (line in Coconut source)
    await assert_(pred(x))  #63 (line in Coconut source)
    return pure(x)  #64 (line in Coconut source)


# The solver, by itself:



@_coconut_tco  #70 (line in Coconut source)
def _satisfies(values: T.Mapping[int, bool], clauses: _coconut.typing.Sequence[_coconut.typing.Sequence[int]]) -> bool:  #70 (line in Coconut source)
    return _coconut_tail_call_of(every)((some((values[abs(x)] == (x > 0) for x in clause)) for clause in clauses))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_satisfies)  #70 (line in Coconut source)


def _random_clauses(seed: int, size: int, amount: int) -> _coconut.typing.Sequence[_coconut.typing.Sequence[int]]:  #74 (line in Coconut source)
    _coconut_where_rng_0 = random.Random(seed)  #79 (line in Coconut source)


    return [  #75 (line in Coconut source)
        [atom * _coconut_where_rng_0.choice([1, -1]) for atom in _coconut_where_rng_0.sample(range(1, size + 1), 3)]  #76 (line in Coconut source)
        for _ in range(amount)]  #77 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_clauses)  #74 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _brute(size: int, clauses: _coconut.typing.Sequence[_coconut.typing.Sequence[int]]) -> bool:  #82 (line in Coconut source)
    return _coconut_tail_call_of(some)(  #83 (line in Coconut source)
        (_satisfies(dict(enumerate(values, 1)), clauses)  #84 (line in Coconut source)
        for values in cartesian_product((False, True), repeat=size)))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_brute)  #82 (line in Coconut source)


def test_solver_random() -> None:  #89 (line in Coconut source)
    problems = [_random_clauses(seed, 9, 38) for seed in range(80)]  #90 (line in Coconut source)
    answers = [solveClauses(9, clauses) for clauses in problems]  #91 (line in Coconut source)
    assert [x is not None for x in answers] == [  #92 (line in Coconut source)
        _brute(9, clauses) for clauses in problems]  #93 (line in Coconut source)
    assert None in answers and some(answers)  #95 (line in Coconut source)
    assert every(  #96 (line in Coconut source)
        (x is None or _satisfies(x, clauses) for x, clauses in zip(answers, problems)))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_solver_random)  #89 (line in Coconut source)


def test_solver_large() -> None:  #101 (line in Coconut source)
    clauses = _random_clauses(1, 120, 480)  #102 (line in Coconut source)
    values = solveClauses(120, clauses)  #103 (line in Coconut source)
    assert values is not None and _satisfies(values, clauses)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_solver_large)  #101 (line in Coconut source)


def test_solver_edges() -> None:  #107 (line in Coconut source)
    assert solveClauses(0, []) == {}  #108 (line in Coconut source)
    assert solveClauses(1, [[],]) is None  #109 (line in Coconut source)
    assert solveClauses(1, [[1,], [-1,]]) is None  #110 (line in Coconut source)
    assert solveClauses(2, [[1, -1], [2, 2]]) == {1: False, 2: True}  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_solver_edges)  #107 (line in Coconut source)


def pigeons(n: int) -> _coconut.typing.Sequence[_coconut.typing.Sequence[int]]:  #114 (line in Coconut source)
    """That n + 1 pigeons are in n holes, alone, which is hard to refute."""  #115 (line in Coconut source)
    return [[_at(p, h, n) for h in range(n)] for p in range(n + 1)] + [  #116 (line in Coconut source)
        [-_at(p, h, n), -_at(q, h, n)]  #117 (line in Coconut source)
        for h in range(n)  #118 (line in Coconut source)
        for p in range(n + 1)  #119 (line in Coconut source)
        for q in range(p)]  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pigeons)  #114 (line in Coconut source)


def _at(pigeon: int, hole: int, n: int) -> int:  #124 (line in Coconut source)
    return pigeon * n + hole + 1  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #124 (line in Coconut source)


def test_solver_restarts() -> None:  #127 (line in Coconut source)
    assert solveClauses(42, pigeons(6)) is None  #128 (line in Coconut source)


# Bits:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_solver_restarts)  #127 (line in Coconut source)


def test_simplification() -> None:  #134 (line in Coconut source)
    x, y = Var(Literal(2)), Var(Literal(3))  #135 (line in Coconut source)
    assert (x & true, x & false, true & x, x | true, x | false) == (x, false, x, true, x)  #136 (line in Coconut source)
    assert (x ^ false, x ^ true, ~~x) == (x, ~x, x)  #137 (line in Coconut source)
    assert ~x == Var(Literal(-2))  #138 (line in Coconut source)
    assert (x & True, True & x, x | False, False | x) == (x, x, x, x)  #139 (line in Coconut source)
    assert (x & y) & x == And((x, y, x))  #140 (line in Coconut source)
    assert and_([]) == true and or_([]) == false  #141 (line in Coconut source)
    assert and_([x, y & x, true]) == And((x, y, x))  #142 (line in Coconut source)
    assert and_([x, false]) == false  #143 (line in Coconut source)
    assert choose(x, y, true) == y and choose(x, y, false) == x  #144 (line in Coconut source)
    assert choose(x, y, x & y) == Mux(x, y, x & y)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_simplification)  #134 (line in Coconut source)


def test_show() -> None:  #148 (line in Coconut source)
    x, y = Var(Literal(2)), Var(Literal(-3))  #149 (line in Coconut source)
    assert show(x) == "Var 2"  #150 (line in Coconut source)
    assert show(x & y) == "And [Var 2,Var (-3)]"  #151 (line in Coconut source)
    assert show(~(x ^ (x & y))) == "Not (Xor (Var 2) (And [Var 2,Var (-3)]))"  #152 (line in Coconut source)
    assert show(Run(pure(true))) == "Run ..."  #153 (line in Coconut source)
    assert show(Bits([true, false])) == "Bits [Var 1,Var (-1)]"  #154 (line in Coconut source)
    assert show(Bit2(true, x)) == "Bit2 (Var 1) (Var 2)"  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show)  #148 (line in Coconut source)


def test_not_a_bool() -> None:  #158 (line in Coconut source)
    assert isinstance(raised(lambda: bool(true)), TypeError)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_not_a_bool)  #158 (line in Coconut source)


def test_other_booleans() -> None:  #162 (line in Coconut source)
    assert and_([True, False]) is False and or_([True, False]) is True  #163 (line in Coconut source)
    assert not_(True) is False and nand([True, True]) is False and nor([False,]) is True  #164 (line in Coconut source)
    assert ((_coconut_op_U3d_U3d_U3e)(True, False)) is False  #165 (line in Coconut source)
    assert not_((true, False)) == (false, True)  #166 (line in Coconut source)
    assert xor((true, False), (true, True)) == (false, True)  #167 (line in Coconut source)
    assert or2((false, False), (true, False)) == (true, False)  #168 (line in Coconut source)
    assert choose(1 > 2, True, True) is True  #169 (line in Coconut source)
    assert choose((true, false), (false, false), true) == (false, false)  #170 (line in Coconut source)
    assert all((lambda x: x), [true, true]) == true and any((lambda x: x), [false,]) == false  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_booleans)  #162 (line in Coconut source)


def test_operators_semantics() -> None:  #174 (line in Coconut source)
    bools = (False, True)  #175 (line in Coconut source)
    rows = [(  #176 (line in Coconut source)
            holds((_coconut_op_U3d_U3d_U3d)(((_coconut_op_U26_U26)(bool_(a), bool_(b))), (a and b))),  #178 (line in Coconut source)
            holds((_coconut_op_U3d_U3d_U3d)(((_coconut_op_U7c_U7c)(bool_(a), bool_(b))), (a or b))),  #179 (line in Coconut source)
            holds((_coconut_op_U3d_U3d_U3d)(((_coconut_op_U3d_U3d_U3e)(bool_(a), bool_(b))), (not a or b))),  #180 (line in Coconut source)
            holds((_coconut_op_U3d_U3d_U3d)(((_coconut_op_U3c_U3f)(bool_(a), bool_(b))), (a < b))),  #181 (line in Coconut source)
            holds((_coconut_op_U3d_U3d_U3d)(((_coconut_op_U3c_U3d_U3f)(bool_(a), bool_(b))), (a <= b))),  #182 (line in Coconut source)
            holds((_coconut_op_U3d_U3d_U3d)(((_coconut_op_U2f_U3d_U3d)(bool_(a), bool_(b))), (a != b)))  #183 (line in Coconut source)
        ) for a in bools for b in bools]  #184 (line in Coconut source)
    assert rows == [(True,) * 6,] * 4  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_operators_semantics)  #174 (line in Coconut source)


@do  #189 (line in Coconut source)
@_coconut_lazy_annotated  #190 (line in Coconut source)
async def truth_table(op: _coconut.typing.Callable[[Bit, Bit], Bit], a: bool, b: bool) -> State[SAT, Bit]:  #190 (line in Coconut source)
    """What op gives, found by the solver rather than by simplification."""  #191 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[Bit, Bit, Bit])  #192 (line in Coconut source)
    x, y, z = await exists(_coconut.Annotated['(_coconut.tuple[Bit, Bit, Bit])', _coconut_type_expr_0])  #192 (line in Coconut source)
    await assert_(((_coconut_op_U3d_U3d_U3d)(x, a)) & ((_coconut_op_U3d_U3d_U3d)(y, b)) & ((_coconut_op_U3d_U3d_U3d)(z, op(x, y))))  #193 (line in Coconut source)
    return pure(z)  #194 (line in Coconut source)



def test_clauses_of_operators() -> None:  #197 (line in Coconut source)
    ops = [(_coconut.operator.and_), (_coconut.operator.or_), (_coconut.operator.xor), (_coconut_op_U3d_U3d_U3e), lambda x, y: choose(x, y, x), lambda x, y: choose(y, ~x, y)]  #198 (line in Coconut source)
    bools = [(a, b) for a in (False, True) for b in (False, True)]  #199 (line in Coconut source)
    assert [[solved(truth_table(op, a, b)) for a, b in bools] for op in ops] == [  #200 (line in Coconut source)
        [a and b for a, b in bools],  #201 (line in Coconut source)
        [a or b for a, b in bools],  #202 (line in Coconut source)
        [a != b for a, b in bools],  #203 (line in Coconut source)
        [not a or b for a, b in bools],  #204 (line in Coconut source)
        [b if a else a for a, b in bools],  #205 (line in Coconut source)
        [(not a) if b else b for a, b in bools]]  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_clauses_of_operators)  #197 (line in Coconut source)


def test_sharing() -> None:  #210 (line in Coconut source)
    x, y, z = Var(Literal(2)), Var(Literal(3)), Var(Literal(4))  #211 (line in Coconut source)
    shared = x & y  #212 (line in Coconut source)
    _, s = runSAT_(assert_((shared ^ z) | (shared ^ ~z)))  #213 (line in Coconut source)
    # one new variable for the shared part, one or two for the xors, and one for the or
    assert s.lastAtom <= 1 + 4  #215 (line in Coconut source)
    deep = reduce(lambda acc, _: (acc ^ z) & x, range(3000), y)  #216 (line in Coconut source)
    assert runSAT_(assert_(deep))[1].lastAtom == 6000  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sharing)  #210 (line in Coconut source)


def test_run() -> None:  #220 (line in Coconut source)
    @do  #221 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"State": lambda: not TYPE_CHECKING and State, "SAT": lambda: not TYPE_CHECKING and SAT, "_coconut": lambda: not TYPE_CHECKING and _coconut, "Bit": lambda: not TYPE_CHECKING and Bit})  #222 (line in Coconut source)
    async def problem() -> State[SAT, (_coconut.typing.Tuple[Bit, Bit])]:  #222 (line in Coconut source)
        x = Run(exists(Bit))  #223 (line in Coconut source)
        await assert_(x & x)  #224 (line in Coconut source)
        return pure((x, ~x))  #225 (line in Coconut source)


    assert solved(problem()) == (True, False)  #227 (line in Coconut source)


# Problems as text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_run)  #220 (line in Coconut source)


def test_dimacs() -> None:  #233 (line in Coconut source)
    @do  #234 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"State": lambda: not TYPE_CHECKING and State, "SAT": lambda: not TYPE_CHECKING and SAT, "T": lambda: not TYPE_CHECKING and T})  #235 (line in Coconut source)
    async def problem() -> State[SAT, T.Any]:  #235 (line in Coconut source)
        _coconut_type_expr_1 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[Bit, Bit])  #236 (line in Coconut source)
        a, b = await exists(_coconut.Annotated['(_coconut.tuple[Bit, Bit])', _coconut_type_expr_1])  #236 (line in Coconut source)
        await assert_(a | b)  #237 (line in Coconut source)
        return assert_(~a)  #238 (line in Coconut source)


    assert dimacsSAT(problem()) == (  #240 (line in Coconut source)
        b"p cnf 4 6\n1 0\n4 3 2 0\n-2 -4 0\n-3 -4 0\n-4 0\n-2 0\n")  #241 (line in Coconut source)
    assert show(runSAT_(assert_(Var(Literal(-2))))[1]) == "SAT 1 ((1) & (-2)) mempty"  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dimacs)  #233 (line in Coconut source)


def test_qdimacs() -> None:  #246 (line in Coconut source)
    @do  #247 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"State": lambda: not TYPE_CHECKING and State, "QSAT": lambda: not TYPE_CHECKING and QSAT, "T": lambda: not TYPE_CHECKING and T})  #248 (line in Coconut source)
    async def problem() -> State[QSAT, T.Any]:  #248 (line in Coconut source)
        await exists(Bit)  #249 (line in Coconut source)
        x = await forall_(Bit)  #250 (line in Coconut source)
        y = await exists(Bit)  #251 (line in Coconut source)
        return assert_((_coconut_op_U3d_U3d_U3d)(x, y))  #252 (line in Coconut source)


    printed = qdimacsQSAT(problem()).decode().splitlines()  #254 (line in Coconut source)
    assert printed[:3] == ["p cnf 5 6", "a 3 0", "e 4 5 0"]  #255 (line in Coconut source)
    # a universal variable can't be the last one
    assert qdimacsQSAT(forall_(Bit)) == b"p cnf 3 1\na 2 0\ne 3 0\n1 0\n"  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_qdimacs)  #246 (line in Coconut source)


class Weighted(_coconut.collections.namedtuple("Weighted", ())):  #260 (line in Coconut source)
    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ()  #260 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)

    def __wdimacsComments__(self) -> _coconut.typing.Sequence[str]:  #261 (line in Coconut source)
        return ["made by hand",]  #261 (line in Coconut source)

    def __wdimacsNumVariables__(self) -> int:  #262 (line in Coconut source)
        return 2  #262 (line in Coconut source)

    def __wdimacsTopWeight__(self) -> int:  #263 (line in Coconut source)
        return 10  #263 (line in Coconut source)


    def __wdimacsClauses__(self) -> T.Any:  #265 (line in Coconut source)
        return [(10, frozenset([1, -2])), (3, frozenset([2,]))]  #266 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #266 (line in Coconut source)

def test_wdimacs() -> None:  #269 (line in Coconut source)
    assert wdimacs(Weighted()) == b"c made by hand\np wcnf 2 2 10\n10 -2 1 0\n3 2 0\n"  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wdimacs)  #269 (line in Coconut source)


def _models(clauses: T.Any, size: int) -> T.Any:  #273 (line in Coconut source)
    return [  #274 (line in Coconut source)
        values  #275 (line in Coconut source)
        for values in cartesian_product((False, True), repeat=size)  #276 (line in Coconut source)
        if _satisfies(  #277 (line in Coconut source)
            dict(enumerate(values, 1)), [list(c.clauseSet) for c in clauses.formulaSet])]  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_models)  #273 (line in Coconut source)


def test_formulas() -> None:  #283 (line in Coconut source)
    a, b, c, d = map(Literal, range(1, 5))  #284 (line in Coconut source)
    assert _models(formulaNot(a, b), 2) == [(False, True), (True, False)]  #285 (line in Coconut source)
    assert _models(formulaOr(a, [b, c]), 3) == [  #286 (line in Coconut source)
        (False, False, False),  #287 (line in Coconut source)
        (True, False, True),  #288 (line in Coconut source)
        (True, True, False),  #289 (line in Coconut source)
        (True, True, True)]  #290 (line in Coconut source)
    rows = _models(formulaFAS(a, b, c, d), 4)  #292 (line in Coconut source)
    assert len(rows) == 8 and all((lambda r: r[0] == (sum(r[1:]) % 2 == 1)), rows)  #293 (line in Coconut source)
    carries = _models(formulaFAC(a, b, c, d), 4)  #294 (line in Coconut source)
    assert len(carries) == 8 and all((lambda r: r[0] == (sum(r[1:]) >= 2)), carries)  #295 (line in Coconut source)
    assert show(Clause(frozenset([2, -1]))) == "-1 | 2"  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_formulas)  #283 (line in Coconut source)


def test_lenses() -> None:  #299 (line in Coconut source)
    _, s = runQSAT_(forall_(Bit))  #300 (line in Coconut source)
    assert view(lastAtom, s) == 2 and view(universals, s) == {2}  #301 (line in Coconut source)
    assert show(view(formula, s)) == "(1)"  #302 (line in Coconut source)


# Codecs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lenses)  #299 (line in Coconut source)


def test_unconstrained() -> None:  #308 (line in Coconut source)
    # (ersatz's own regression test)
    sol = solutionFrom({1: True}, SAT())  #310 (line in Coconut source)
    b1, b2 = Var(Literal(2)), Var(Literal(3))  #311 (line in Coconut source)
    assert decode(sol, [b1, ~b1, b2, ~b2, b1 | b2, b1 & b2]) == Just(  #312 (line in Coconut source)
        [False, True, False, True, False, False])  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unconstrained)  #308 (line in Coconut source)


def test_decode_containers() -> None:  #317 (line in Coconut source)
    sol = solutionFrom({1: True}, SAT())  #318 (line in Coconut source)
    assert decode(sol, (true, [false,], {"a": true})) == Just(  #319 (line in Coconut source)
        (True, [False,], {"a": True}))  #320 (line in Coconut source)
    assert decode(sol, Just(true)) == Just(Just(True))  #322 (line in Coconut source)
    assert decode(sol, nothing) == Just(nothing)  #323 (line in Coconut source)
    assert decode(sol, [Left(true), Right(false)]) == Just([Left(True), Right(False)])  #324 (line in Coconut source)
    assert decode(sol, []) == Just([])  #325 (line in Coconut source)
    assert decode(sol, ()) == Just(())  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_decode_containers)  #317 (line in Coconut source)


def test_encode() -> None:  #329 (line in Coconut source)
    assert encode(Bit, True) == true  #330 (line in Coconut source)
    assert encode(Bits, 6) == Bits([false, true, true])  #331 (line in Coconut source)
    assert encode(Bit4, 6) == Bit4(false, true, true, false)  #332 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[Bit, Bits])  #333 (line in Coconut source)
    assert encode(_coconut.Annotated['(_coconut.tuple[Bit, Bits])', _coconut_type_expr_2], (False, 1)) == (false, Bits([true,]))  #333 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Bit]  #334 (line in Coconut source)
    assert encode(_coconut.Annotated['_coconut.typing.Sequence[Bit]', _coconut_type_expr_3], [True, False]) == [true, false]  #334 (line in Coconut source)
    assert raised(lambda: encode(Bits, -1)) is not None  #335 (line in Coconut source)


# Numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encode)  #329 (line in Coconut source)


def _run_numbers(op: T.Any, tp: T.Any) -> T.Any:  #341 (line in Coconut source)
    return [  #342 (line in Coconut source)
        [solved(_computed(op, tp, x, y)) for x in range(0, 16, 5)]  #343 (line in Coconut source)
        for y in range(0, 16, 3)]  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_numbers)  #341 (line in Coconut source)


@do  #348 (line in Coconut source)
@_coconut_lazy_annotated  #349 (line in Coconut source)
async def _computed(op: T.Any, tp: T.Any, x: int, y: int) -> State[SAT, T.Any]:  #349 (line in Coconut source)
    a = await exists(tp)  #350 (line in Coconut source)
    b = await exists(tp)  #351 (line in Coconut source)
    await assert_(((_coconut_op_U3d_U3d_U3d)(a, x)) & ((_coconut_op_U3d_U3d_U3d)(b, y)))  #352 (line in Coconut source)
    return pure(op(a, b))  #353 (line in Coconut source)



def _expected(op: T.Any) -> T.Any:  #356 (line in Coconut source)
    return [[op(x, y) for x in range(0, 16, 5)] for y in range(0, 16, 3)]  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #356 (line in Coconut source)


def test_arithmetic() -> None:  #360 (line in Coconut source)
    assert _run_numbers(lambda x, y: bits(x) + y, Bit4) == _expected((_coconut.operator.add))  #361 (line in Coconut source)
    assert _run_numbers(lambda x, y: bits(x) * bits(y), Bit4) == _expected((_coconut.operator.mul))  #362 (line in Coconut source)
    assert _run_numbers(lambda x, y: bits(x) - y, Bit4) == _expected(  #363 (line in Coconut source)
        lambda x, y: max(0, x - y))  #364 (line in Coconut source)
    assert _run_numbers(lambda x, y: x + y, Bit4) == _expected(lambda x, y: (x + y) % 16)  #366 (line in Coconut source)
    assert _run_numbers(lambda x, y: x - y, Bit4) == _expected(lambda x, y: (x - y) % 16)  #367 (line in Coconut source)
    assert _run_numbers(lambda x, y: x * y, Bit4) == _expected(lambda x, y: x * y % 16)  #368 (line in Coconut source)
    assert _run_numbers(lambda x, y: ((_coconut_op_U3c_U3f)(x, y), (_coconut_op_U3c_U3d_U3f)(x, y), (_coconut_op_U3e_U3f)(x, y), (_coconut_op_U3e_U3d_U3f)(x, y), (_coconut_op_U3d_U3d_U3d)(x, y)), Bit4) == (  #369 (line in Coconut source)
        _expected(lambda x, y: (x < y, x <= y, x > y, x >= y, x == y)))  #370 (line in Coconut source)
    assert _run_numbers(lambda x, y: (x & y, x | y, x ^ y, ~x, -y), Bit4) == (  #372 (line in Coconut source)
        _expected(lambda x, y: (x & y, x | y, x ^ y, 15 - x, -y % 16)))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arithmetic)  #360 (line in Coconut source)


def test_parity() -> None:  #377 (line in Coconut source)
    assert solved(_computed(lambda x, y: (isOdd(x), isEven(y)), Bit4, 5, 5)) == (  #378 (line in Coconut source)
        True,  #379 (line in Coconut source)
        False)  #380 (line in Coconut source)
    assert isOdd(Bits([])) == false  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parity)  #377 (line in Coconut source)


def test_subtraction_solves() -> None:  #385 (line in Coconut source)
    assert solved(constrained(Bit8, lambda x: (_coconut_op_U3d_U3d_U3d)(bits(x) * 3 + 4, 100))) == 32  #386 (line in Coconut source)
    assert solved(constrained(Bit8, lambda x: (_coconut_op_U3d_U3d_U3d)(100 - bits(x), 58))) == 42  #387 (line in Coconut source)
    assert solved(constrained(Bit4, lambda x: (_coconut_op_U3d_U3d_U3d)(bits(x) * 2, 7))) is None  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_subtraction_solves)  #385 (line in Coconut source)


@do  #391 (line in Coconut source)
@_coconut_lazy_annotated  #392 (line in Coconut source)
async def factors(n: int) -> State[SAT, (_coconut.typing.Tuple[Bit4, Bit4])]:  #392 (line in Coconut source)
    x = await exists(Bit4)  #393 (line in Coconut source)
    y = await exists(Bit4)  #394 (line in Coconut source)
    await assert_((_coconut_op_U3c_U3f)(1, x))  #395 (line in Coconut source)
    await assert_((_coconut_op_U3c_U3d_U3f)(x, y))  #396 (line in Coconut source)
    await assert_((_coconut_op_U3d_U3d_U3d)(bits(x) * bits(y), n))  #397 (line in Coconut source)
    return pure((x, y))  #398 (line in Coconut source)



def test_factors() -> None:  #401 (line in Coconut source)
    assert solved(factors(143)) == (11, 13)  #402 (line in Coconut source)
    assert solved(factors(127)) is None  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_factors)  #401 (line in Coconut source)


@do  #406 (line in Coconut source)
@_coconut_lazy_annotated  #407 (line in Coconut source)
async def _counted(n: int, pred: T.Any) -> State[SAT, T.Any]:  #407 (line in Coconut source)
    xs = [await exists(Bit) for _ in range(n)]  #408 (line in Coconut source)
    await assert_(pred(xs))  #409 (line in Coconut source)
    return pure(xs)  #410 (line in Coconut source)



def test_counting() -> None:  #413 (line in Coconut source)
    assert [sum(solved(_counted(9, _coconut_partial(exactly, k)))) for k in range(10)] == list(range(10))  #414 (line in Coconut source)
    assert solved(_counted(4, _coconut_partial(exactly, 5))) is None  #415 (line in Coconut source)
    assert sum(solved(_counted(9, lambda xs: atleast(7, xs) & atmost(7, xs)))) == 7  #416 (line in Coconut source)
    assert solved(_counted(4, lambda xs: atmost(1, xs) & xs[0] & xs[3])) is None  #417 (line in Coconut source)


# Comparing structures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_counting)  #413 (line in Coconut source)


def test_equatable_structures() -> None:  #423 (line in Coconut source)
    assert holds((_coconut_op_U3d_U3d_U3d)([1, 2], [1, 2])) and not holds((_coconut_op_U3d_U3d_U3d)([1,], [1, 2]))  #424 (line in Coconut source)
    assert holds((_coconut_op_U3d_U3d_U3d)({"a": true}, {"a": true})) and not holds((_coconut_op_U3d_U3d_U3d)({"a": true}, {"b": true}))  #425 (line in Coconut source)
    assert holds((_coconut_op_U3d_U3d_U3d)(Just(true), Just(true))) and holds((_coconut_op_U2f_U3d_U3d)(Just(true), nothing))  #426 (line in Coconut source)
    assert holds((_coconut_op_U3d_U3d_U3d)((1, "x"), (1, "x"))) and holds((_coconut_op_U2f_U3d_U3d)("x", "y"))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_equatable_structures)  #423 (line in Coconut source)


def test_orderable_structures() -> None:  #430 (line in Coconut source)
    assert holds((_coconut_op_U3c_U3f)([1,], [1, 2])) and holds((_coconut_op_U3e_U3f)([2,], [1, 5])) and not holds((_coconut_op_U3c_U3f)([1,], [1,]))  #431 (line in Coconut source)
    assert holds((_coconut_op_U3c_U3d_U3f)([1,], [1,]))  #432 (line in Coconut source)
    assert holds((_coconut_op_U3c_U3f)((1, 2), (1, 3))) and holds((_coconut_op_U3c_U3f)(nothing, Just(0)))  #433 (line in Coconut source)
    assert holds((_coconut_op_U3c_U3f)(Left(5), Right(0))) and not holds((_coconut_op_U3c_U3d_U3f)(Right(0), Left(5)))  #434 (line in Coconut source)
    assert holds((_coconut_op_U3c_U3f)({"a": 1}, {"a": 1, "b": 0})) and holds((_coconut_op_U3e_U3f)({"a": 2}, {"a": 1, "b": 0}))  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_orderable_structures)  #430 (line in Coconut source)


@do  #438 (line in Coconut source)
@_coconut_lazy_annotated  #439 (line in Coconut source)
async def two_words() -> State[SAT, T.Any]:  #439 (line in Coconut source)
    """Two words of three letters, with one between them."""  #440 (line in Coconut source)
    chars = [await exists(BitChar) for _ in range(3)]  #441 (line in Coconut source)
    await assert_(all((lambda c: ((_coconut_op_U3c_U3d_U3f)("a", c)) & ((_coconut_op_U3c_U3d_U3f)(c, "z"))), chars))  #442 (line in Coconut source)
    await assert_((_coconut_op_U3c_U3f)(["c", "a", "t"], chars))  #443 (line in Coconut source)
    await assert_((_coconut_op_U3c_U3f)(chars, ["c", "a", "v"]))  #444 (line in Coconut source)
    return pure(chars)  #445 (line in Coconut source)



def test_characters() -> None:  #448 (line in Coconut source)
    assert solved(two_words()) == ["c", "a", "u"]  #449 (line in Coconut source)
    assert solved(constrained(BitChar, lambda c: (_coconut_op_U3e_U3f)(c, "\U0010ffff"))) is None  #450 (line in Coconut source)
    assert encode(BitChar, "a").getBits == encode(Bits, 97)  #451 (line in Coconut source)


# Types of your own:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_characters)  #448 (line in Coconut source)


class Cell(_coconut.NamedTuple("Cell", [("row", 'Bit3'), ("column", 'Bit3')])):  #457 (line in Coconut source)
    __slots__ = ()  #457 (line in Coconut source)
    _coconut_is_data = True  #457 (line in Coconut source)
    __match_args__ = ('row', 'column')  #457 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #457 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #457 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #457 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #457 (line in Coconut source)
    def __eq__(self, other):  #457 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #457 (line in Coconut source)
    def __hash__(self):  #457 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #457 (line in Coconut source)
    if not TYPE_CHECKING:  #457 (line in Coconut source)
        row: Bit3  #457 (line in Coconut source)
        column: Bit3  #457 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #457 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #457 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #457 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #457 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #457 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (row, column,) = _coconut.data_field_getters(2)  #457 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #457 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('row', 'column'))  #457 (line in Coconut source)


def test_records() -> None:  #460 (line in Coconut source)
    @do  #461 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"State": lambda: not TYPE_CHECKING and State, "SAT": lambda: not TYPE_CHECKING and SAT, "T": lambda: not TYPE_CHECKING and T, "Cell": lambda: not TYPE_CHECKING and Cell})  #462 (line in Coconut source)
    async def problem() -> State[SAT, T.List[Cell]]:  #462 (line in Coconut source)
        a = await exists(Cell)  #463 (line in Coconut source)
        b = await exists(Cell)  #464 (line in Coconut source)
        await assert_((_coconut_op_U3d_U3d_U3d)(a, Cell(encode(Bit3, 5), encode(Bit3, 2))))  #465 (line in Coconut source)
        await assert_(((_coconut_op_U3c_U3f)(b, a)) & ((_coconut_op_U3d_U3d_U3d)(b.row, 5)) & ((_coconut_op_U3e_U3f)(b.column, 0)))  #466 (line in Coconut source)
        return pure([a, b])  #467 (line in Coconut source)


    assert solved(problem()) == [Cell(5, 2), Cell(5, 1)]  # type: ignore  #469 (line in Coconut source)


# Puzzles:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_records)  #460 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def queens(n: int) -> State[SAT, T.List[T.List[Bit]]]:  #475 (line in Coconut source)
    @do  #476 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"State": lambda: not TYPE_CHECKING and State, "SAT": lambda: not TYPE_CHECKING and SAT, "T": lambda: not TYPE_CHECKING and T, "Bit": lambda: not TYPE_CHECKING and Bit})  #477 (line in Coconut source)
    async def problem() -> State[SAT, T.List[T.List[Bit]]]:  #477 (line in Coconut source)
        board = [[await exists(Bit) for _ in range(n)] for _ in range(n) if _coconut_sentinel or await _coconut_sentinel]  #478 (line in Coconut source)
        squares = [(x, y) for x in range(n) for y in range(n)]  #479 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #480 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #480 (line in Coconut source)
            if TYPE_CHECKING:  #480 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #480 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #480 (line in Coconut source)
                x = _coconut.unmatched  #482 (line in Coconut source)
                y = _coconut.unmatched  #482 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #482 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #480 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #480 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #480 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[0]  #480 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #480 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #480 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #480 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_8[1]  #480 (line in Coconut source)
            if _coconut_match_kwargs:  #480 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #480 (line in Coconut source)
            x = _coconut_match_set_name_x  #480 (line in Coconut source)
            y = _coconut_match_set_name_y  #480 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #480 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #480 (line in Coconut source)
            return x + y  #482 (line in Coconut source)

        @_coconut_match_params('1 _coconut_match_arg_0')  #480 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #480 (line in Coconut source)
            if TYPE_CHECKING:  #480 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #480 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #480 (line in Coconut source)
                x = _coconut.unmatched  #482 (line in Coconut source)
                y = _coconut.unmatched  #482 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #482 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #480 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #480 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #480 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[0]  #480 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #480 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #480 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_9[0]  #480 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_9[1]  #480 (line in Coconut source)
            if _coconut_match_kwargs:  #480 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #480 (line in Coconut source)
            x = _coconut_match_set_name_x  #480 (line in Coconut source)
            y = _coconut_match_set_name_y  #480 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #480 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #480 (line in Coconut source)
            return x - y  #482 (line in Coconut source)

        lines = [  #480 (line in Coconut source)
            collectby(line, squares).values()  #481 (line in Coconut source)
            for line in (_coconut.operator.itemgetter((0)), _coconut.operator.itemgetter((1)), (_coconut_lambda_0), (_coconut_lambda_1))]  #482 (line in Coconut source)
        await mapM_(lambda row: assert_(or_(row)), board)  #484 (line in Coconut source)
        await mapM_(assert_, [  #485 (line in Coconut source)
            ~(board[x][y] & board[u][v])  #486 (line in Coconut source)
            for group in lines  #487 (line in Coconut source)
            for line in group  #488 (line in Coconut source)
            for (x, y) in line  #489 (line in Coconut source)
            for (u, v) in line  #490 (line in Coconut source)
            if (x, y) < (u, v)])  #491 (line in Coconut source)
        return pure(board)  #493 (line in Coconut source)


    return _coconut_tail_call_of(problem)()  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queens)  #475 (line in Coconut source)


def test_queens() -> None:  #498 (line in Coconut source)
    board = solved(queens(8))  #499 (line in Coconut source)
    places = [row.index(True) for row in board]  #500 (line in Coconut source)
    assert [sum(row) for row in board] == [1,] * 8  #501 (line in Coconut source)
    assert len({*places}) == 8  #502 (line in Coconut source)
    assert len({x + y for x, y in enumerate(places)}) == 8  #503 (line in Coconut source)
    assert len({x - y for x, y in enumerate(places)}) == 8  #504 (line in Coconut source)
    assert solved(queens(3)) is None  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_queens)  #498 (line in Coconut source)


_sudoku = """
53..7....
6..195...
.98....6.
8...6...3
4..8.3..1
7...2...6
.6....28.
...419..5
....8..79
""".split()  #518 (line in Coconut source)


@do  #521 (line in Coconut source)
@_coconut_lazy_annotated  #522 (line in Coconut source)
async def sudoku(given: _coconut.typing.Sequence[str]) -> State[SAT, T.List[T.List[Bit4]]]:  #522 (line in Coconut source)
    grid = [[await exists(Bit4) for _ in range(9)] for _ in range(9) if _coconut_sentinel or await _coconut_sentinel]  #523 (line in Coconut source)
    groups = (  #524 (line in Coconut source)
        grid  #525 (line in Coconut source)
        + list(zip(*grid))  #526 (line in Coconut source)
        + [  #527 (line in Coconut source)
            [grid[y + i][x + j] for i in range(3) for j in range(3)]  #528 (line in Coconut source)
            for x in (0, 3, 6)  #529 (line in Coconut source)
            for y in (0, 3, 6)])  #530 (line in Coconut source)
    await mapM_(assert_, [  #533 (line in Coconut source)
        any((lambda digit: (_coconut_op_U3d_U3d_U3d)(cell, digit)), range(1, 10)) for row in grid for cell in row])  #534 (line in Coconut source)
    await mapM_(assert_, [(_coconut_op_U2f_U3d_U3d)(  #536 (line in Coconut source)
        a, b) for group in groups for n, a in enumerate(group) for b in group[:n]])  #537 (line in Coconut source)
    await mapM_(assert_, [(_coconut_op_U3d_U3d_U3d)(  #539 (line in Coconut source)
        cell, int(char))  #540 (line in Coconut source)
        for row, chars in zip(grid, given)  #541 (line in Coconut source)
        for cell, char in zip(row, chars)  #542 (line in Coconut source)
        if char != "."])  #543 (line in Coconut source)
    return pure(grid)  #545 (line in Coconut source)



def test_sudoku() -> None:  #548 (line in Coconut source)
    assert ["".join(map(str, row)) for row in solved(sudoku(_sudoku))] == [  #549 (line in Coconut source)
        "534678912",  #550 (line in Coconut source)
        "672195348",  #551 (line in Coconut source)
        "198342567",  #552 (line in Coconut source)
        "859761423",  #553 (line in Coconut source)
        "426853791",  #554 (line in Coconut source)
        "713924856",  #555 (line in Coconut source)
        "961537284",  #556 (line in Coconut source)
        "287419635",  #557 (line in Coconut source)
        "345286179"]  #558 (line in Coconut source)


# Quantifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sudoku)  #548 (line in Coconut source)


def test_forall() -> None:  #565 (line in Coconut source)
    @do  #566 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "T": lambda: not TYPE_CHECKING and T, "Bit": lambda: not TYPE_CHECKING and Bit, "State": lambda: not TYPE_CHECKING and State, "QSAT": lambda: not TYPE_CHECKING and QSAT})  #567 (line in Coconut source)
    async def problem(ok: _coconut.typing.Callable[[T.Any, T.Any, T.Any], Bit]) -> State[QSAT, T.Any]:  #567 (line in Coconut source)
        x = await exists(Bit2)  #568 (line in Coconut source)
        y = await forall_(Bit2)  #569 (line in Coconut source)
        z = await exists(Bit2)  #570 (line in Coconut source)
        await assert_(ok(x, y, z))  #571 (line in Coconut source)
        return pure(x)  #572 (line in Coconut source)


    assert solved(problem(lambda x, y, _: (_coconut_op_U3c_U3d_U3f)(x, y)), expansion) == 0  #574 (line in Coconut source)
    assert solved(problem(lambda x, y, _: (_coconut_op_U3e_U3d_U3f)(x, y)), expansion) == 3  #575 (line in Coconut source)
    assert solved(problem(lambda x, y, _: (_coconut_op_U3d_U3d_U3d)(x, y)), expansion) is None  #576 (line in Coconut source)
    # z is chosen after y
    assert solved(problem(lambda x, y, z: ((_coconut_op_U3d_U3d_U3d)(z, y)) & ((_coconut_op_U3d_U3d_U3d)(x, 2))), expansion) == 2  #578 (line in Coconut source)


# In other monads:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forall)  #565 (line in Coconut source)


def test_over_io() -> None:  #584 (line in Coconut source)
    @do  #585 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"StateT": lambda: not TYPE_CHECKING and StateT, "SAT": lambda: not TYPE_CHECKING and SAT, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #586 (line in Coconut source)
    async def problem() -> StateT[SAT, IO, T.Any]:  #586 (line in Coconut source)
        limit = await liftIO(IO(lambda: 5))  #587 (line in Coconut source)
        x = await exists(Bit4)  #588 (line in Coconut source)
        await assert_(((_coconut_op_U3e_U3f)(x, limit)) & ((_coconut_op_U3c_U3f)(x, limit + 2)))  #589 (line in Coconut source)
        return pure(x)  #590 (line in Coconut source)


    assert solved(problem()) == 6  #592 (line in Coconut source)


# Relations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_over_io)  #584 (line in Coconut source)


def test_relations() -> None:  #598 (line in Coconut source)
    bnds = ((0, 0), (3, 3))  #599 (line in Coconut source)

    @do  #601 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"State": lambda: not TYPE_CHECKING and State, "SAT": lambda: not TYPE_CHECKING and SAT, "T": lambda: not TYPE_CHECKING and T})  #602 (line in Coconut source)
    async def problem() -> State[SAT, T.Any]:  #602 (line in Coconut source)
        r = await R.relation(bnds)  #603 (line in Coconut source)
        await assert_(R.irreflexive(r) & R.regular(1, r) & R.at(r, (0, 2)))  #604 (line in Coconut source)
        await assert_(R.connected(r) & R.at(r, (2, 1)))  #605 (line in Coconut source)
        return pure(r)  #606 (line in Coconut source)


    arr = solved(problem())  #608 (line in Coconut source)
    assert R.table(arr) == ". . * .\n. . . *\n. * . .\n* . . .\n"  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_relations)  #598 (line in Coconut source)


@_coconut_tco  #612 (line in Coconut source)
def _fixed(size: int, pairs: T.Any) -> R.Relation:  #612 (line in Coconut source)
    return _coconut_tail_call_of(R.buildFrom)(((0, 0), (size - 1, size - 1)), lambda pair: bool_(pair in pairs))  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed)  #612 (line in Coconut source)


def _pairs(r: R.Relation) -> T.Any:  #616 (line in Coconut source)
    """The pairs in a relation without variables."""  #617 (line in Coconut source)
    return [pair for pair, x in zip(R.indices(r), array_elems(solved(State.__pure__(r)))) if x]  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairs)  #616 (line in Coconut source)


def test_relation_operations() -> None:  #621 (line in Coconut source)
    r = _fixed(4, [(0, 1), (1, 2)])  #622 (line in Coconut source)
    assert _pairs(R.mirror(r)) == [(1, 0), (2, 1)]  #623 (line in Coconut source)
    assert _pairs(R.product(r, r)) == [(0, 2),]  #624 (line in Coconut source)
    assert _pairs(R.power(2, r)) == [(0, 2),]  #625 (line in Coconut source)
    assert _pairs(R.transitive_closure(r)) == [(0, 1), (0, 2), (1, 2)]  #626 (line in Coconut source)
    assert len(_pairs(R.equivalence_closure(r))) == 10  #627 (line in Coconut source)
    assert len(_pairs(R.complement(r))) == 14  #628 (line in Coconut source)
    assert _pairs(R.difference(r, _fixed(4, [(1, 2),]))) == [(0, 1),]  #629 (line in Coconut source)
    assert solved(State.__pure__(R.card(r))) == 2  #630 (line in Coconut source)
    assert raised(lambda: R.union(r, _fixed(3, []))) is not None  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_relation_operations)  #621 (line in Coconut source)


def test_relation_properties() -> None:  #634 (line in Coconut source)
    r = _fixed(4, [(0, 1), (1, 2), (0, 2)])  #635 (line in Coconut source)
    assert holds(R.transitive(r)) and not holds(  #636 (line in Coconut source)
        R.transitive(_fixed(4, [(0, 1), (1, 2)])))  #637 (line in Coconut source)
    assert holds(R.anti_symmetric(r)) and not holds(R.symmetric(r))  #639 (line in Coconut source)
    assert (  #640 (line in Coconut source)
        holds(R.irreflexive(r)) and not holds(R.reflexive(r)) and not holds(R.total(r)))  #641 (line in Coconut source)
    assert holds(R.max_out_degree(2, r)) and not holds(R.max_out_degree(1, r))  #643 (line in Coconut source)
    assert holds(R.min_in_degree(0, r)) and not holds(R.min_in_degree(1, r))  #644 (line in Coconut source)
    assert holds(R.empty(_fixed(2, []))) and holds(  #645 (line in Coconut source)
        R.complete(R.complement(_fixed(2, []))))  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_relation_properties)  #634 (line in Coconut source)


def test_rewriting() -> None:  #650 (line in Coconut source)
    diamond = _fixed(4, [(0, 1), (0, 2), (1, 3), (2, 3)])  #651 (line in Coconut source)
    fork = _fixed(3, [(0, 1), (0, 2)])  #652 (line in Coconut source)
    loop = _fixed(2, [(0, 1), (1, 0)])  #653 (line in Coconut source)
    rows = [  #654 (line in Coconut source)
        [holds(f(r)) for r in (diamond, fork, loop)]  #655 (line in Coconut source)
        for f in (  #656 (line in Coconut source)
            R.terminating,  #657 (line in Coconut source)
            R.locally_confluent,  #658 (line in Coconut source)
            R.confluent,  #659 (line in Coconut source)
            R.semiconfluent,  #660 (line in Coconut source)
            R.convergent,  #661 (line in Coconut source)
            R.nf_property,  #662 (line in Coconut source)
            R.unique_nfs,  #663 (line in Coconut source)
            R.unique_nfs_reduction)]  #664 (line in Coconut source)
    assert rows == [  #667 (line in Coconut source)
        [True, True, False],  #668 (line in Coconut source)
        [True, False, True],  #669 (line in Coconut source)
        [True, False, True],  #670 (line in Coconut source)
        [True, False, True],  #671 (line in Coconut source)
        [True, False, False],  #672 (line in Coconut source)
        [True, False, True],  #673 (line in Coconut source)
        [True, False, True],  #674 (line in Coconut source)
        [True, False, True]]  #675 (line in Coconut source)
    assert [solved(R.assert_terminating(r)) is not None for r in (diamond, fork, loop)] == [  #677 (line in Coconut source)
        True, True, False]  #678 (line in Coconut source)
    assert [solved(R.assert_convergent(r)) is not None for r in (diamond, fork, loop)] == [  #680 (line in Coconut source)
        True, False, False]  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rewriting)  #650 (line in Coconut source)


def test_symmetric_relation() -> None:  #685 (line in Coconut source)
    @do  #686 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"State": lambda: not TYPE_CHECKING and State, "SAT": lambda: not TYPE_CHECKING and SAT, "T": lambda: not TYPE_CHECKING and T})  #687 (line in Coconut source)
    async def problem() -> State[SAT, T.Any]:  #687 (line in Coconut source)
        r = await R.symmetric_relation(((0, 0), (4, 4)))  #688 (line in Coconut source)
        await assert_(R.irreflexive(r) & R.regular(2, r))  #689 (line in Coconut source)
        return pure(r)  #690 (line in Coconut source)


    _, s = runSAT_(R.symmetric_relation(((0, 0), (4, 4))))  #692 (line in Coconut source)
    assert s.lastAtom == 16, TYPE_CHECKING or _coconut_assert_msg('s.lastAtom == 16', 's.lastAtom', s.lastAtom)  #693 (line in Coconut source)
    rows = R.table(solved(problem())).split("\n")[:-1]  #694 (line in Coconut source)
    assert [row.count("*") for row in rows] == [2,] * 5  #695 (line in Coconut source)
    assert ["".join(col) for col in zip(*rows)][::2] == [  #696 (line in Coconut source)
        row.replace(" ", "") for row in rows]  #697 (line in Coconut source)


# Solvers that are programs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_symmetric_relation)  #685 (line in Coconut source)


def test_parse_solution() -> None:  #704 (line in Coconut source)
    assert parseSolution5("c hello\ns SATISFIABLE\nv 1 -2\nv 3 0\n") == {  #705 (line in Coconut source)
        1: True,  #706 (line in Coconut source)
        2: False,  #707 (line in Coconut source)
        3: True}  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_solution)  #704 (line in Coconut source)


def test_no_solvers() -> None:  #712 (line in Coconut source)
    missing = trySolvers(  #713 (line in Coconut source)
        [minisatPath("no-such-solver"), kissatPath("no-such-solver-either")])  #714 (line in Coconut source)
    exc = raised(lambda: unIO(solveWith(missing, factors(6))))  #716 (line in Coconut source)
    assert isinstance(exc, NoSolvers) and len(exc.errors) == 2  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_solvers)  #712 (line in Coconut source)


@_coconut_tco  #720 (line in Coconut source)
def _script(tmp_path: T.Any, body: str) -> str:  #720 (line in Coconut source)
    path = tmp_path / "solver"  #721 (line in Coconut source)
    path.write_text("#!/bin/sh\n" + body, encoding="utf-8")  #722 (line in Coconut source)
    path.chmod(0o755)  #723 (line in Coconut source)
    return _coconut_tail_call_of(str)(path)  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_script)  #720 (line in Coconut source)


@needs_sh  #727 (line in Coconut source)
@_coconut_lazy_annotated  #728 (line in Coconut source)
def test_solver_programs(tmp_path: T.Any) -> None:  #728 (line in Coconut source)
    printing = _script(  #729 (line in Coconut source)
        tmp_path,  #730 (line in Coconut source)
        "grep -q '^p cnf 2 ' $1 && echo 's SATISFIABLE' && echo 'v 1 2 0'\nexit 10\n")  #731 (line in Coconut source)
    found = [  #733 (line in Coconut source)
        unIO(solveWith(solver(printing), exists(Bit)))  #734 (line in Coconut source)
        for solver in (kissatPath, lingelingPath, cryptominisat5Path)]  #735 (line in Coconut source)
    assert found == [(Satisfied(), Just(True)),] * 3  #737 (line in Coconut source)
    writing = _script(tmp_path, "printf 'SAT\\n1 2 0\\n' > $2; exit 10\n")  #738 (line in Coconut source)
    assert unIO(solveWith(minisatPath(writing), exists(Bit))) == (  #739 (line in Coconut source)
        Satisfied(),  #740 (line in Coconut source)
        Just(True))  #741 (line in Coconut source)
    refuting = _script(tmp_path, "echo UNSAT > $2; exit 20\n")  #743 (line in Coconut source)
    assert unIO(solveWith(minisatPath(refuting), exists(Bit))) == (  #744 (line in Coconut source)
        Unsatisfied(),  #745 (line in Coconut source)
        nothing)  #746 (line in Coconut source)
    z3_like = _script(  #748 (line in Coconut source)
        tmp_path, "[ $1 = -dimacs ] && echo 's SATISFIABLE' && echo 'v 1 2 0'\n")  #749 (line in Coconut source)
    assert unIO(solveWith(z3Path(z3_like), exists(Bit))) == (Satisfied(), Just(True))  #751 (line in Coconut source)



@needs_sh  #754 (line in Coconut source)
@_coconut_lazy_annotated  #755 (line in Coconut source)
def test_depqbf(tmp_path: T.Any) -> None:  #755 (line in Coconut source)
    program = _script(  #756 (line in Coconut source)
        tmp_path,  #757 (line in Coconut source)
        "if [ $1 = --version ]; then echo 'DepQBF 6.03' >&2; exit 0; fi\n"  #758 (line in Coconut source)
        + "[ \"$2 $3\" = '--qdo --no-dynamic-nenofex' ] || exit 1\n"  #759 (line in Coconut source)
        + "echo 's cnf 1 3 2'; echo 'V 2 0'; exit 10\n")  #760 (line in Coconut source)
    assert unIO(solveWith(depqbfPath(program), exists(Bit))) == (Satisfied(), Just(True))  #762 (line in Coconut source)



def test_results() -> None:  #765 (line in Coconut source)
    assert Unsolved() < Unsatisfied() < Satisfied()  #766 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_results)  #765 (line in Coconut source)
