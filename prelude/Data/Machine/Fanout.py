#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xddca6edc

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Machine/Fanout.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Fanout: giving each input to several processes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import mappend  #7 (line in Coconut source)
from prelude.base.classes import mconcat  #7 (line in Coconut source)
from prelude.Data.Machine.Is import Is  #8 (line in Coconut source)
from prelude.Data.Machine.Is import Refl  #8 (line in Coconut source)
from prelude.Data.Machine.Type import Acting  #9 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #9 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #9 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #9 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #9 (line in Coconut source)
from prelude.Data.Machine.Type import acting  #9 (line in Coconut source)
from prelude.Data.Machine.Type import force  #9 (line in Coconut source)
from prelude.Data.Machine.Type import stopped  #9 (line in Coconut source)

if TYPE_CHECKING:  #20 (line in Coconut source)
    _P = _coconut.TypeAliasType("_P", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _P = _coconut_type_alias('_P', 'MachineT[T.Any, T.Any]', _coconut.globals())  #20 (line in Coconut source)



@_coconut_tco  #23 (line in Coconut source)
def fanout(ps: _coconut.typing.Sequence[MachineT[Is[T.Any], T.Any]]) -> MachineT[Is[T.Any], T.Any]:  #23 (line in Coconut source)
    """
    fanout :: (Monad m, Semigroup r) => [ProcessT m a r] -> ProcessT m a r
    -- gives each input to all of the processes, and what they give for it, put
    --  together, if any of them gives anything
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(_gather)(tuple(ps), (), (), False)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fanout)  #23 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def fanoutSteps(ps: _coconut.typing.Sequence[MachineT[Is[T.Any], T.Any]]) -> MachineT[Is[T.Any], T.Any]:  #32 (line in Coconut source)
    """
    fanoutSteps :: (Monad m, Monoid r) => [ProcessT m a r] -> ProcessT m a r
    -- fanout, which gives something for every input, even if it's empty
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(_gather)(tuple(ps), (), (), True)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fanoutSteps)  #32 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def _gather(  #40 (line in Coconut source)
    ps: T.Tuple[_P, ...],  #41 (line in Coconut source)
    waiting: T.Tuple[T.Any, ...],  #42 (line in Coconut source)
    given: T.Tuple[T.Any, ...],  #43 (line in Coconut source)
    always: bool  #44 (line in Coconut source)
    ) -> _P:  #45 (line in Coconut source)
    """Gets every process to where it waits for an input, collecting what they give."""  #46 (line in Coconut source)
    while True:  #40 (line in Coconut source)
        if not ps:  #47 (line in Coconut source)
            after = _wait(waiting, always)  #48 (line in Coconut source)
            if always:  #49 (line in Coconut source)
                return _coconut_tail_call_of(Yield)(mconcat(given), after)  #50 (line in Coconut source)
            if given:  #51 (line in Coconut source)
                return _coconut_tail_call_of(Yield)(reduce(mappend, given), after)  #51 (line in Coconut source)
            return after  #51 (line in Coconut source)
        p, *rest = ps  #52 (line in Coconut source)
        _coconut_case_match_to_0 = force(p)  #53 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
        if TYPE_CHECKING:  #54 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #54 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #54 (line in Coconut source)
            _coconut_match_set_name_more = _coconut.unmatched  #54 (line in Coconut source)
            x = _coconut.unmatched  #54 (line in Coconut source)
            more = _coconut.unmatched  #54 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #54 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #54 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #54 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #54 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_match_temp_0[1]  #54 (line in Coconut source)
                _coconut_case_match_check_0 = True  #54 (line in Coconut source)
        if _coconut_case_match_check_0:  #54 (line in Coconut source)
            x = _coconut_match_set_name_x  #54 (line in Coconut source)
            more = _coconut_match_set_name_more  #54 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #54 (line in Coconut source)
            try:  #55 (line in Coconut source)
                _coconut_tre_check_0 = _gather is _coconut_recursive_func_0  #55 (line in Coconut source)
            except _coconut.NameError:  #55 (line in Coconut source)
                _coconut_tre_check_0 = False  #55 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #55 (line in Coconut source)
                (ps, waiting, given, always,) = ((more, *rest), waiting, (*given, x), always,)  #55 (line in Coconut source)
                continue  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                return _coconut_tail_call_of(_gather)((more, *rest), waiting, (*given, x), always)  #55 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #56 (line in Coconut source)
                _coconut_match_set_name_asking = _coconut.unmatched  #56 (line in Coconut source)
                asking = _coconut.unmatched  #56 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #56 (line in Coconut source)
                _coconut_match_set_name_asking = _coconut_case_match_to_0  #56 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #56 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_case_match_check_0:  #56 (line in Coconut source)
                asking = _coconut_match_set_name_asking  #56 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #56 (line in Coconut source)
                try:  #57 (line in Coconut source)
                    _coconut_tre_check_0 = _gather is _coconut_recursive_func_0  #57 (line in Coconut source)
                except _coconut.NameError:  #57 (line in Coconut source)
                    _coconut_tre_check_0 = False  #57 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #57 (line in Coconut source)
                    (ps, waiting, given, always,) = ((*rest,), (*waiting, asking), given, always,)  #57 (line in Coconut source)
                    continue  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    return _coconut_tail_call_of(_gather)((*rest,), (*waiting, asking), given, always)  #57 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #58 (line in Coconut source)
                _coconut_match_set_name_action = _coconut.unmatched  #58 (line in Coconut source)
                action = _coconut.unmatched  #58 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #58 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #58 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_2[0]  #58 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_case_match_check_0:  #58 (line in Coconut source)
                action = _coconut_match_set_name_action  #58 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #58 (line in Coconut source)
                return _coconut_tail_call_of(acting)(action, lambda m: _gather((m, *rest), waiting, given, always))  #59 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #60 (line in Coconut source)
            return _coconut_tail_call_of(_gather)((*rest,), waiting, given, always)  #61 (line in Coconut source)
        return None  #40 (line in Coconut source)

_coconut_recursive_func_0 = _gather  #40 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gather)  #40 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def _wait(waiting: T.Tuple[T.Any, ...], always: bool) -> _P:  #64 (line in Coconut source)
    if waiting:  #68 (line in Coconut source)
        return _coconut_tail_call_of(Await)(  #65 (line in Coconut source)
            (lambda x: _gather(tuple((p.func(x) for p in waiting)), (), (), always)), Refl,  #66 (line in Coconut source)
            Later(lambda: _gather(tuple((p.otherwise for p in waiting)), (), (), always)))  #67 (line in Coconut source)
    return stopped  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #64 (line in Coconut source)


__all__ = [  #71 (line in Coconut source)
    "fanout",  #72 (line in Coconut source)
    "fanoutSteps"]  #73 (line in Coconut source)
