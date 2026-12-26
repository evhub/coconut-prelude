#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x67ec396e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Haxl/Core/Profile.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haxl.Core.Profile: labels for parts of a computation, and what happened in each.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Unit  #7 (line in Coconut source)

from prelude.Haxl.Core.Flags import ReportProfiling  #9 (line in Coconut source)
from prelude.Haxl.Core.Flags import testReportFlag  #9 (line in Coconut source)
from prelude.Haxl.Core.Monad import Blocked  #10 (line in Coconut source)
from prelude.Haxl.Core.Monad import Enter  #10 (line in Coconut source)
from prelude.Haxl.Core.Monad import Env  #10 (line in Coconut source)
from prelude.Haxl.Core.Monad import GenHaxl  #10 (line in Coconut source)
from prelude.Haxl.Core.Monad import ProfileCurrent  #10 (line in Coconut source)
from prelude.Haxl.Core.Monad import Result  #10 (line in Coconut source)
from prelude.Haxl.Core.Monad import asHaxl  #10 (line in Coconut source)
from prelude.Haxl.Core.Monad import atomicModifyRef  #10 (line in Coconut source)
from prelude.Haxl.Core.Monad import modifyRef  #10 (line in Coconut source)
from prelude.Haxl.Core.Monad import readRef  #10 (line in Coconut source)
from prelude.Haxl.Core.Monad import runStep  #10 (line in Coconut source)
from prelude.Haxl.Core.Stats import CallId  #14 (line in Coconut source)
from prelude.Haxl.Core.Stats import Profile  #14 (line in Coconut source)
from prelude.Haxl.Core.Stats import ProfileData  #14 (line in Coconut source)
from prelude.Haxl.Core.Stats import ProfileFetch  #14 (line in Coconut source)
from prelude.Haxl.Core.Stats import ProfileKey  #14 (line in Coconut source)
from prelude.Haxl.Core.Stats import ProfileLabel  #14 (line in Coconut source)
from prelude.Haxl.Core.Stats import ProfileMemo  #14 (line in Coconut source)
from prelude.Haxl.Core.Stats import Timestamp  #14 (line in Coconut source)
from prelude.Haxl.Core.Stats import _now  #14 (line in Coconut source)
from prelude.Haxl.Core.Stats import emptyProfileData  #14 (line in Coconut source)


@_coconut_tco  #20 (line in Coconut source)
def isProfiling(e: Env) -> bool:  #20 (line in Coconut source)
    """Whether a computation should keep track of what happens in its labels."""  #21 (line in Coconut source)
    return _coconut_tail_call_of(testReportFlag)(ReportProfiling(), e.flags.report)  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProfiling)  #20 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def withLabel(label: ProfileLabel, action: T.Any) -> GenHaxl:  #25 (line in Coconut source)
    """
    withLabel :: ProfileLabel -> GenHaxl u w a -> GenHaxl u w a
    -- names a computation, for profiles (ReportProfiling) and for the stacks of
    --  labels in exceptions (ReportExceptionLabelStack)
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(  #31 (line in Coconut source)
        lambda e: collectProfileData(label, asHaxl(action), e) if isProfiling(e) else action)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLabel)  #25 (line in Coconut source)


def _keyOf(label: ProfileLabel, e: Env) -> ProfileKey:  #36 (line in Coconut source)
    """The key of a label inside of the current one, making a new one if there isn't any."""  #37 (line in Coconut source)
    position = (label, e.profCurrent.profCurrentKey)  #38 (line in Coconut source)
    atomicModifyRef(e.profRef, _coconut_partial(_withKey, position))  #39 (line in Coconut source)
    return readRef(e.profRef).profileTree[position]  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keyOf)  #36 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def _withKey(position: (_coconut.typing.Tuple[ProfileLabel, ProfileKey]), p: Profile) -> Profile:  #43 (line in Coconut source)
    if position in p.profileTree:  #44 (line in Coconut source)
        return p  #44 (line in Coconut source)
    return _coconut_tail_call_of(Profile)(  #45 (line in Coconut source)
            p.profile, p.profileTree | {position: p.profileNextKey}, p.profileNextKey + 1)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_withKey)  #43 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def collectProfileData(label: ProfileLabel, action: GenHaxl, e: Env) -> T.Any:  #51 (line in Coconut source)

        if e.profCurrent.profLabelStack[0] == label:  #53 (line in Coconut source)
            return action  #53 (line in Coconut source)
        return _profiling(label, _keyOf(label, e), False, action, e)  #54 (line in Coconut source)


else:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    @_coconut_match_params('0 label, action, e', {"label": 'ProfileLabel', "action": 'GenHaxl', "e": 'Env', "return": 'T.Any'})  #51 (line in Coconut source)
    def collectProfileData(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("label" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("label")  #53 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #53 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #53 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_0  #53 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_1  #53 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_2  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                label = _coconut_match_set_name_label  #53 (line in Coconut source)
                action = _coconut_match_set_name_action  #53 (line in Coconut source)
                e = _coconut_match_set_name_e  #53 (line in Coconut source)
                if e.profCurrent.profLabelStack[0] == label:  #53 (line in Coconut source)

                    return action  #53 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut_match_check_0 = False  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("label" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("label")  #54 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #54 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #54 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_3  #54 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_4  #54 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_5  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                label = _coconut_match_set_name_label  #54 (line in Coconut source)
                action = _coconut_match_set_name_action  #54 (line in Coconut source)
                e = _coconut_match_set_name_e  #54 (line in Coconut source)

                return _coconut_tail_call_of(_profiling)(label, _keyOf(label, e), False, action, e)  #54 (line in Coconut source)



        if _coconut_match_check_0 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def collectProfileData', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




@_coconut_tco  #57 (line in Coconut source)
def _profiling(  #57 (line in Coconut source)
    label: ProfileLabel,  #58 (line in Coconut source)
    key: ProfileKey,  #59 (line in Coconut source)
    isCont: bool,  #60 (line in Coconut source)
    action: GenHaxl,  #61 (line in Coconut source)
    e: Env  #62 (line in Coconut source)
    ) -> Result:  #63 (line in Coconut source)
    inner = e.with_(  #64 (line in Coconut source)
        profCurrent=ProfileCurrent(key, [label, *e.profCurrent.profLabelStack]))  #65 (line in Coconut source)
    return _coconut_tail_call_of(Enter)(  #67 (line in Coconut source)
        inner,  #68 (line in Coconut source)
        action,  #69 (line in Coconut source)
        _coconut_partial(_profiled, label, key, isCont, e.profCurrent.profCurrentKey, e, _now()))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_profiling)  #57 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def _profiled(  #74 (line in Coconut source)
    label: ProfileLabel,  #75 (line in Coconut source)
    key: ProfileKey,  #76 (line in Coconut source)
    isCont: bool,  #77 (line in Coconut source)
    caller: ProfileKey,  #78 (line in Coconut source)
    e: Env,  #79 (line in Coconut source)
    start: Timestamp,  #80 (line in Coconut source)
    result: Result  #81 (line in Coconut source)
    ) -> Result:  #82 (line in Coconut source)
    time = _now() - start  #83 (line in Coconut source)
    changeProfile(e, key, lambda d: ProfileData(  #84 (line in Coconut source)
        d.profileFetches,  #85 (line in Coconut source)
        d.profileLabelHits + int(not isCont),  #86 (line in Coconut source)
        d.profileMemos,  #87 (line in Coconut source)
        d.profileTime + time))  #88 (line in Coconut source)
    # (what a label's time is for doesn't include the labels that are inside of it)
    _addTime(e, caller, -time)  #91 (line in Coconut source)
    _coconut_case_match_to_0 = result  #92 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #93 (line in Coconut source)
    if TYPE_CHECKING:  #93 (line in Coconut source)
        _coconut_match_set_name_ivar = _coconut_sentinel  #93 (line in Coconut source)
        _coconut_match_set_name_cont = _coconut_sentinel  #93 (line in Coconut source)
        ivar = _coconut_sentinel  #93 (line in Coconut source)
        cont = _coconut_sentinel  #93 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Blocked):  #93 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Blocked, 'Blocked', 2)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #93 (line in Coconut source)
            _coconut_match_set_name_ivar = _coconut_match_temp_6[0]  #93 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_match_temp_6[1]  #93 (line in Coconut source)
            _coconut_case_match_check_0 = True  #93 (line in Coconut source)
    if _coconut_case_match_check_0:  #93 (line in Coconut source)
        ivar = _coconut_match_set_name_ivar  #93 (line in Coconut source)
        cont = _coconut_match_set_name_cont  #93 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #93 (line in Coconut source)
        return _coconut_tail_call_of(Blocked)(  #94 (line in Coconut source)
            ivar, GenHaxl(lambda later: _profiling(label, key, True, cont, later)))  #95 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            try: assert not _coconut.isinstance(result, _coconut.unhandled_data_type(Blocked, 2)[0] or Blocked)  #97 (line in Coconut source)
            finally: pass  #97 (line in Coconut source)
        return result  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_profiled)  #74 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _addTime(e: Env, key: ProfileKey, time: int) -> Unit:  #101 (line in Coconut source)
    return _coconut_tail_call_of(changeProfile)(  #101 (line in Coconut source)
        e, key, lambda d: ProfileData(  #102 (line in Coconut source)
            d.profileFetches, d.profileLabelHits, d.profileMemos, d.profileTime + time))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_addTime)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def changeProfile(e: Env, key: ProfileKey, func: _coconut.typing.Callable[[ProfileData], ProfileData]) -> Unit:  #108 (line in Coconut source)
    """Changes what's known about a label."""  #109 (line in Coconut source)
    return _coconut_tail_call_of(modifyRef)(e.profRef, lambda p: Profile(  #110 (line in Coconut source)
        p.profile | {key: func(p.profile.get(key, emptyProfileData))},  #111 (line in Coconut source)
        p.profileTree,  #112 (line in Coconut source)
        p.profileNextKey))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changeProfile)  #108 (line in Coconut source)


def profileCont(action: T.Any, e: Env) -> Result:  #117 (line in Coconut source)
    """What a computation that was waiting results in, counting the time for the label it's in."""  #118 (line in Coconut source)
    start = _now()  #119 (line in Coconut source)
    result = runStep(e, action)  #120 (line in Coconut source)
    _addTime(e, e.profCurrent.profCurrentKey, _now() - start)  #121 (line in Coconut source)
    return result  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(profileCont)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def incrementMemoHitCounterFor(e: Env, callId: CallId, wasCached: bool) -> Unit:  #125 (line in Coconut source)
    """Notes that a memoized computation was used, if that's being kept track of."""  #126 (line in Coconut source)
    if isProfiling(e):  #132 (line in Coconut source)
        return _coconut_tail_call_of(changeProfile)(e, e.profCurrent.profCurrentKey, lambda d: ProfileData(  #127 (line in Coconut source)
            d.profileFetches,  #128 (line in Coconut source)
            d.profileLabelHits,  #129 (line in Coconut source)
            [ProfileMemo(callId, wasCached), *d.profileMemos],  #130 (line in Coconut source)
            d.profileTime))  #131 (line in Coconut source)
    return ()  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incrementMemoHitCounterFor)  #125 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def addProfileFetch(e: Env, callId: CallId, wasCached: bool) -> Unit:  #135 (line in Coconut source)
    """Notes that something was requested, if that's being kept track of."""  #136 (line in Coconut source)
    if isProfiling(e):  #142 (line in Coconut source)
        return _coconut_tail_call_of(changeProfile)(e, e.profCurrent.profCurrentKey, lambda d: ProfileData(  #137 (line in Coconut source)
            [ProfileFetch(callId, e.memoKey, wasCached), *d.profileFetches],  #138 (line in Coconut source)
            d.profileLabelHits,  #139 (line in Coconut source)
            d.profileMemos,  #140 (line in Coconut source)
            d.profileTime))  #141 (line in Coconut source)
    return ()  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addProfileFetch)  #135 (line in Coconut source)


__all__ = [  #145 (line in Coconut source)
    "isProfiling",  #146 (line in Coconut source)
    "withLabel",  #147 (line in Coconut source)
    "collectProfileData",  #148 (line in Coconut source)
    "changeProfile",  #149 (line in Coconut source)
    "profileCont",  #150 (line in Coconut source)
    "incrementMemoHitCounterFor",  #151 (line in Coconut source)
    "addProfileFetch"]  #152 (line in Coconut source)
