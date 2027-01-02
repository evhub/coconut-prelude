#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdbb51484

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Control/Monad/Bayes/Enumerator.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Bayes.Enumerator: the exact distribution of a model whose draws
all have finitely many values.

    enumerator(sprinkler())    # [(False, 0.6...), (True, 0.3...)]

Every way that a model can go is followed. The values of poisson and
geometric go on forever, so here they end once the rest all together have a
probability below 1e-15.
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



import math as _math  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.Control.Monad.Bayes.Class import logCategorical  #15 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import score  #15 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import uniformD  #15 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import At  #16 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Choice  #16 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Count  #16 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Done  #16 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Lift  #16 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Measure  #16 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Score  #16 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import outcomes  #16 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import resume  #16 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import start  #16 (line in Coconut source)
from prelude.Numeric.Log import Log  #28 (line in Coconut source)
from prelude.Numeric.Log import toLog  #28 (line in Coconut source)
from prelude.Numeric.Log import sum as _logSum  #29 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    Enumerator = _coconut.TypeAliasType("Enumerator", 'Measure[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    Enumerator = _coconut_type_alias('Enumerator', 'Measure[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #31 (line in Coconut source)



@_coconut_tco  #34 (line in Coconut source)
def _followed(todo: T.Any, done: T.Any) -> T.Any:  #34 (line in Coconut source)
    """
    The results of a model with their weights, last first, as a linked list.
    todo is another of what's left to be followed: iterators of the weights
    of values that were drawn, and what they lead to.
    """  #39 (line in Coconut source)
    while True:  #34 (line in Coconut source)
        if todo is None:  #40 (line in Coconut source)
            return done  #41 (line in Coconut source)
        ways, rest_ = todo  #42 (line in Coconut source)
        _coconut_case_match_to_0 = next(ways, None)  #43 (line in Coconut source)
        if not TYPE_CHECKING:  #44 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #44 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
        if TYPE_CHECKING:  #44 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #44 (line in Coconut source)
        if _coconut_case_match_to_0 is None:  #44 (line in Coconut source)
            _coconut_case_match_check_0 = True  #44 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #44 (line in Coconut source)
            try:  #45 (line in Coconut source)
                _coconut_tre_check_0 = _followed is _coconut_recursive_func_0  #45 (line in Coconut source)
            except _coconut.NameError:  #45 (line in Coconut source)
                _coconut_tre_check_0 = False  #45 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #45 (line in Coconut source)
                (todo, done,) = (rest_, done,)  #45 (line in Coconut source)
                continue  #45 (line in Coconut source)
            else:  #45 (line in Coconut source)
                return _coconut_tail_call_of(_followed)(rest_, done)  #45 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #46 (line in Coconut source)
            if not TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #46 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #46 (line in Coconut source)
                if TYPE_CHECKING:  #46 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #46 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #46 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #46 (line in Coconut source)
                    _coconut_match_set_name_weight = _coconut.unmatched  #46 (line in Coconut source)
                    x = _coconut.unmatched  #46 (line in Coconut source)
                    weight = _coconut.unmatched  #46 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #46 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_case_match_to_0[0]  #46 (line in Coconut source)
                    _coconut_match_set_name_weight = _coconut_case_match_to_0[1]  #46 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #46 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Done, 'Done', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #46 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #46 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_case_match_check_0:  #46 (line in Coconut source)
                    x = _coconut_match_set_name_x  #46 (line in Coconut source)
                    weight = _coconut_match_set_name_weight  #46 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #46 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Done(x), weight)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #46 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #46 (line in Coconut source)
                try:  #47 (line in Coconut source)
                    _coconut_tre_check_0 = _followed is _coconut_recursive_func_0  #47 (line in Coconut source)
                except _coconut.NameError:  #47 (line in Coconut source)
                    _coconut_tre_check_0 = False  #47 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #47 (line in Coconut source)
                    (todo, done,) = (todo, ((x, weight), done),)  #47 (line in Coconut source)
                    continue  #47 (line in Coconut source)
                else:  #47 (line in Coconut source)
                    return _coconut_tail_call_of(_followed)(todo, ((x, weight), done))  #47 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #48 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #48 (line in Coconut source)
                if TYPE_CHECKING:  #48 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #48 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #48 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut.unmatched  #48 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut.unmatched  #48 (line in Coconut source)
                    _coconut_match_set_name_weight = _coconut.unmatched  #48 (line in Coconut source)
                    w = _coconut.unmatched  #48 (line in Coconut source)
                    conts = _coconut.unmatched  #48 (line in Coconut source)
                    weight = _coconut.unmatched  #48 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #48 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_case_match_to_0[0]  #48 (line in Coconut source)
                    _coconut_match_set_name_weight = _coconut_case_match_to_0[1]  #48 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At)):  #48 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_3, At, 'At', 2)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #48 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_0[0]  #48 (line in Coconut source)
                            _coconut_match_set_name_conts = _coconut_match_temp_0[1]  #48 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_4, Score if TYPE_CHECKING or _coconut_type(Score) is _coconut_type else _coconut_checkable(Score)):  #48 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Score, 'Score', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                                if _coconut_match_temp_5 is not None:  #48 (line in Coconut source)
                                    _coconut_match_set_name_w = _coconut_match_temp_5[0]  #48 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #48 (line in Coconut source)
                if _coconut_case_match_check_0:  #48 (line in Coconut source)
                    w = _coconut_match_set_name_w  #48 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #48 (line in Coconut source)
                    weight = _coconut_match_set_name_weight  #48 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #48 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (At(Score(w), conts), weight)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #48 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #48 (line in Coconut source)
                try:  #49 (line in Coconut source)
                    _coconut_tre_check_0 = _followed is _coconut_recursive_func_0  #49 (line in Coconut source)
                except _coconut.NameError:  #49 (line in Coconut source)
                    _coconut_tre_check_0 = False  #49 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #49 (line in Coconut source)
                    (todo, done,) = ((iter([(resume((), conts), weight * w),]), todo), done,)  #49 (line in Coconut source)
                    continue  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    return _coconut_tail_call_of(_followed)((iter([(resume((), conts), weight * w),]), todo), done)  #49 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #50 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #50 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #50 (line in Coconut source)
                    _coconut_match_set_name_instruction = _coconut.unmatched  #50 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut.unmatched  #50 (line in Coconut source)
                    _coconut_match_set_name_weight = _coconut.unmatched  #50 (line in Coconut source)
                    instruction = _coconut.unmatched  #50 (line in Coconut source)
                    conts = _coconut.unmatched  #50 (line in Coconut source)
                    weight = _coconut.unmatched  #50 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #50 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_case_match_to_0[0]  #50 (line in Coconut source)
                    _coconut_match_set_name_weight = _coconut_case_match_to_0[1]  #50 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_6 or _coconut.isinstance(_coconut_match_temp_6, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))):  #50 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, At, 'At', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #50 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #50 (line in Coconut source)
                            _coconut_match_set_name_instruction = _coconut_match_temp_7[0]  #50 (line in Coconut source)
                            _coconut_match_set_name_conts = _coconut_match_temp_7[1]  #50 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_case_match_check_0:  #50 (line in Coconut source)
                    instruction = _coconut_match_set_name_instruction  #50 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #50 (line in Coconut source)
                    weight = _coconut_match_set_name_weight  #50 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #50 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (At(instruction, conts), weight)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #50 (line in Coconut source)
                each = ((resume(x, conts), weight * p) for x, p in _values(instruction))  #51 (line in Coconut source)
                return _coconut_tail_call_of(_followed)((each, todo), done)  #52 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #43 (line in Coconut source)
                if _coconut_case_match_to_0 is None:  #43 (line in Coconut source)
                    _coconut.match_already_handled()  #43 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #43 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut_case_match_to_0[0]  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Done, 1)[0] or Done) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(At, 2)[0] or At):  #43 (line in Coconut source)
                        _coconut.match_already_handled()  #43 (line in Coconut source)
                    else:  #43 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #43 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #43 (line in Coconut source)
                else:  #43 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #43 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #43 (line in Coconut source)
        return None  #34 (line in Coconut source)
_coconut_recursive_func_0 = _followed  #34 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_followed)  #34 (line in Coconut source)


if TYPE_CHECKING:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def _values(instruction: T.Any) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, _coconut.typing.Union[Log, float]])]:  #55 (line in Coconut source)
        """What a draw can give, with the probabilities."""  #55 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Choice, 'Choice', 2)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Count, 'Count', 1)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Lift, 'Lift', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Lift, 'Lift', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        if _coconut.isinstance(instruction, Choice):  #58 (line in Coconut source)
            values = _coconut.data_fields_tuple(_coconut.fields_of(Choice)(instruction))[0]  #58 (line in Coconut source)
            ps = _coconut.data_fields_tuple(_coconut.fields_of(Choice)(instruction))[1]  #58 (line in Coconut source)
            return zip(values, ps)  #58 (line in Coconut source)
        if _coconut.isinstance(instruction, Count):  #59 (line in Coconut source)
            dist = _coconut.data_fields_tuple(_coconut.fields_of(Count)(instruction))[0]  #59 (line in Coconut source)
            return outcomes(dist)  #59 (line in Coconut source)
        _coconut_case_item_0 = instruction  #60 (line in Coconut source)
        if _coconut.bool():  #60 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Lift)  #60 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(Lift)(_coconut_case_item_0))[0]  #60 (line in Coconut source)
            if (isinstance)(m, Measure):  #60 (line in Coconut source)
                return logExplicit(m)  #60 (line in Coconut source)
        if _coconut.isinstance(instruction, Lift):  #61 (line in Coconut source)
            raise ValueError("a model that does IO can't be enumerated")  #62 (line in Coconut source)
        raise ValueError(  #64 (line in Coconut source)
            "infinitely supported random variables are not supported in Enumerator")  #65 (line in Coconut source)


else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('1 instruction', {"instruction": 'T.Any', "return": '_coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, _coconut.typing.Union[Log, float]])]'})  #55 (line in Coconut source)
    def _values(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """What a draw can give, with the probabilities."""  #55 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        if not TYPE_CHECKING:  #55 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_sentinel  #55 (line in Coconut source)
        if not _coconut_match_check_0:  #58 (line in Coconut source)
            if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Choice if TYPE_CHECKING or _coconut_type(Choice) is _coconut_type else _coconut_checkable(Choice)):  #58 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Choice, 'Choice', 2)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_values = _coconut_match_temp_10[0]  #58 (line in Coconut source)
                        _coconut_match_set_name_ps = _coconut_match_temp_10[1]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #58 (line in Coconut source)
                        _coconut_match_check_0 = None  #58 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Choice, 'Choice', 2, ())  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                values = _coconut_match_set_name_values  #58 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #58 (line in Coconut source)

                return zip(values, ps)  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Count if TYPE_CHECKING or _coconut_type(Count) is _coconut_type else _coconut_checkable(Count)):  #59 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Count, 'Count', 1)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #59 (line in Coconut source)
                        _coconut_match_set_name_dist = _coconut_match_temp_12[0]  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #59 (line in Coconut source)
                        _coconut_match_check_0 = None  #59 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, Count, 'Count', 1, ())  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                dist = _coconut_match_set_name_dist  #59 (line in Coconut source)

                return _coconut_tail_call_of(outcomes)(dist)  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Lift if TYPE_CHECKING or _coconut_type(Lift) is _coconut_type else _coconut_checkable(Lift)):  #60 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_13, Lift, 'Lift', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_8[0]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #60 (line in Coconut source)
                        _coconut_match_check_0 = None  #60 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, Lift, 'Lift', 1, ())  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                m = _coconut_match_set_name_m  #60 (line in Coconut source)
                if (isinstance)(m, Measure):  #60 (line in Coconut source)

                    return _coconut_tail_call_of(logExplicit)(m)  #60 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut_match_check_0 = False  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #61 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_8 is _coconut_match_temp_14 or _coconut.isinstance(_coconut_match_temp_14, Lift if TYPE_CHECKING or _coconut_type(Lift) is _coconut_type else _coconut_checkable(Lift))):  #61 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Lift, 'Lift', 1) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_14 else _coconut_match_temp_14  # type: _coconut_matched_fields  #61 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #61 (line in Coconut source)
                        _coconut_match_check_0 = None  #61 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, Lift, 'Lift', 1, ())  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)

                raise ValueError("a model that does IO can't be enumerated")  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)

                raise ValueError(  #64 (line in Coconut source)
                    "infinitely supported random variables are not supported in Enumerator")  #65 (line in Coconut source)



        if not _coconut_match_check_0:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _values', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #55 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #69 (line in Coconut source)

def logExplicit(m: Measure[_coconut_typevar_A_1]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_1, Log])]:  #69 (line in Coconut source)
    """
    logExplicit :: Enumerator a -> [(a, Log Double)]
    -- every way that a model can go, with its weight
    """  #73 (line in Coconut source)
    return [*unfold(ident, _followed((iter([(start(m), Log(0.0)),]), None), None)),][::-1]  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logExplicit)  #69 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #77 (line in Coconut source)

def explicit(m: Measure[_coconut_typevar_A_2]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_2, float])]:  #77 (line in Coconut source)
    """
    explicit :: Enumerator a -> [(a, Double)]
    """  #80 (line in Coconut source)
    return [(x, float(w)) for x, w in logExplicit(m)]  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicit)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def evidence(m: Measure[T.Any]) -> Log:  #84 (line in Coconut source)
    """
    evidence :: Enumerator a -> Log Double
    -- the weights of all of the ways together
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(_logSum)((w for _, w in logExplicit(m)))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evidence)  #84 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #92 (line in Coconut source)

def compact(weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_3, T.Any])]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_3, T.Any])]:  #92 (line in Coconut source)
    """
    compact :: (Num r, Ord a, Ord r) => [(a, r)] -> [(a, r)]
    -- each value once, with the most likely first
    """  #96 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(x) for [x, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #98 (line in Coconut source)
    else:  #97 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #97 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #97 (line in Coconut source)
                x = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, _))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #97 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2)):  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, _))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #97 (line in Coconut source)
            if _coconut_match_kwargs:  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, _))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            x = _coconut_match_set_name_x  #97 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #97 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
            return x  #98 (line in Coconut source)

    if TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(w) for [_coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #98 (line in Coconut source)
    else:  #97 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #97 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #97 (line in Coconut source)
                w = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, w))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_args[0]  #97 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2)):  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, w))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_17[1]  #97 (line in Coconut source)
            if _coconut_match_kwargs:  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, w))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            w = _coconut_match_set_name_w  #97 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #97 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
            return w  #98 (line in Coconut source)

    totals: T.Dict[T.Any, T.Any] = (collectby)(  #97 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(x) for [x, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), weighted, value_func=(((lambda _coconut_lambda_arg_0: ([(w) for [_coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), reduce_func=(_coconut.operator.add))  #98 (line in Coconut source)
    if TYPE_CHECKING:  #100 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(-w) for [_coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #100 (line in Coconut source)
    else:  #100 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #100 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #100 (line in Coconut source)
                w = _coconut.unmatched  #100 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, w))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_args[0]  #100 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2)):  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, w))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_18[1]  #100 (line in Coconut source)
            if _coconut_match_kwargs:  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, w))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
            w = _coconut_match_set_name_w  #100 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #100 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)
            return -w  #100 (line in Coconut source)

    return sorted(sorted(totals.items(), key=_coconut.operator.itemgetter((0))), key=(((lambda _coconut_lambda_arg_0: ([(-w) for [_coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compact)  #92 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #103 (line in Coconut source)

def normalizeWeights(weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_4, T.Any])]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_4, T.Any])]:  #103 (line in Coconut source)
    """
    normalizeWeights :: Fractional b => [(a, b)] -> [(a, b)]
    """  #106 (line in Coconut source)
    pairs = list(weighted)  #107 (line in Coconut source)
    total = reduce((_coconut.operator.add), [w for _, w in pairs], 0)  #108 (line in Coconut source)
    return [(x, w / total) for x, w in pairs]  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizeWeights)  #103 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #112 (line in Coconut source)

def enumerator(m: Measure[_coconut_typevar_A_5]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_5, float])]:  #112 (line in Coconut source)
    """
    enumerator :: Ord a => Enumerator a -> [(a, Double)]
    -- the values that a model can have, with their probabilities, given its factors
    """  #116 (line in Coconut source)
    ways = logExplicit(m)  #117 (line in Coconut source)
    total = _logSum((w for _, w in ways))  #118 (line in Coconut source)
    return [(x, p) for x, p in compact(((x, float(w / total)) for x, w in ways)) if p != 0]  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumerator)  #112 (line in Coconut source)


enumerate_ = enumerator  #122 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def mass(m: Measure[_coconut_typevar_A_6], x: _coconut_typevar_A_6) -> float:  #125 (line in Coconut source)
    """
    mass :: Ord a => Enumerator a -> a -> Double
    -- the probability of one value
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(dict(enumerator(m)).get)(x, 0.0)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mass)  #125 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def expectation(func: _coconut.typing.Callable[[_coconut_typevar_A_7], float], m: Measure[_coconut_typevar_A_7]) -> float:  #133 (line in Coconut source)
    """
    expectation :: (a -> Double) -> Enumerator a -> Double
    -- the mean of a function of the result
    """  #137 (line in Coconut source)
    ways = logExplicit(m)  #138 (line in Coconut source)
    total = _logSum((w for _, w in ways))  #139 (line in Coconut source)
    return _coconut_tail_call_of(_math.fsum)((func(x) * float(w / total) for x, w in ways))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectation)  #133 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #143 (line in Coconut source)

def normalForm(m: Measure[_coconut_typevar_A_8]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_8, float])]:  #143 (line in Coconut source)
    """
    normalForm :: Ord a => Enumerator a -> [(a, Double)]
    -- each value once, with its weight
    """  #147 (line in Coconut source)
    return [(x, w) for x, w in compact(explicit(m)) if w != 0]  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalForm)  #143 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def toEmpirical(xs: _coconut.typing.Iterable[_coconut_typevar_A_9]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_9, float])]:  #151 (line in Coconut source)
    """
    toEmpirical :: (Fractional b, Ord a, Ord b) => [a] -> [(a, b)]
    -- how often each of these is there, as in a sample
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(normalizeWeights)(compact(((x, 1) for x in xs)))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEmpirical)  #151 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def toEmpiricalWeighted(weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_10, T.Any])]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_10, T.Any])]:  #159 (line in Coconut source)
    """
    toEmpiricalWeighted :: (Fractional b, Ord a, Ord b) => [(a, b)] -> [(a, b)]
    -- the same for a sample with weights
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(normalizeWeights)(compact(weighted))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEmpiricalWeighted)  #159 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def fromList(weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_11, _coconut.typing.Union[Log, float]])]) -> Measure[_coconut_typevar_A_11]:  #167 (line in Coconut source)
    """
    fromList :: [(a, Log Double)] -> Enumerator a
    -- a model with these results, and their weights
    """  #171 (line in Coconut source)
    pairs = [(x, toLog(w)) for x, w in weighted]  #172 (line in Coconut source)
    total = _logSum((w for _, w in pairs))  #173 (line in Coconut source)
    values = tuple((x for x, _ in pairs))  #174 (line in Coconut source)
    chosen = (  #175 (line in Coconut source)
        Measure(Choice(values, [float(w / total) for _, w in pairs]))  #176 (line in Coconut source)
        if total  #177 (line in Coconut source)
        else uniformD(values))  #178 (line in Coconut source)
    return _coconut_tail_call_of(score(total).__bind__)(lambda _: chosen)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #167 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def enumerateToDistribution(m: Measure[_coconut_typevar_A_12]) -> Measure[_coconut_typevar_A_12]:  #183 (line in Coconut source)
    """
    enumerateToDistribution :: MonadDistribution n => Enumerator a -> n a
    -- a model without factors that has the same distribution
    """  #187 (line in Coconut source)
    ways = logExplicit(m)  #188 (line in Coconut source)
    return _coconut_tail_call_of(logCategorical([w for _, w in ways]).__fmap__)(lambda i: ways[i][0])  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumerateToDistribution)  #183 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def removeZeros(m: Measure[_coconut_typevar_A_13]) -> Measure[_coconut_typevar_A_13]:  #192 (line in Coconut source)
    """
    removeZeros :: Enumerator a -> Enumerator a
    -- without the ways that have been ruled out
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(((x, w) for x, w in logExplicit(m) if w))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeZeros)  #192 (line in Coconut source)


__all__ = [  #200 (line in Coconut source)
    "Enumerator",  #201 (line in Coconut source)
    "logExplicit",  #202 (line in Coconut source)
    "explicit",  #203 (line in Coconut source)
    "evidence",  #204 (line in Coconut source)
    "compact",  #205 (line in Coconut source)
    "normalizeWeights",  #206 (line in Coconut source)
    "enumerator",  #207 (line in Coconut source)
    "enumerate_",  #208 (line in Coconut source)
    "mass",  #209 (line in Coconut source)
    "expectation",  #210 (line in Coconut source)
    "normalForm",  #211 (line in Coconut source)
    "toEmpirical",  #212 (line in Coconut source)
    "toEmpiricalWeighted",  #213 (line in Coconut source)
    "fromList",  #214 (line in Coconut source)
    "enumerateToDistribution",  #215 (line in Coconut source)
    "removeZeros"]  #216 (line in Coconut source)
