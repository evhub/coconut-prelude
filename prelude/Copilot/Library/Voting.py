#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x664ebf65

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Copilot/Library/Voting.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Copilot.Library.Voting: what most of several streams say, by the algorithm of Boyer and Moore.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

from prelude.Copilot.Core import badUsage  #7 (line in Coconut source)
from prelude.Copilot.Language.Operators import constant  #8 (line in Coconut source)
from prelude.Copilot.Language.Operators import constW32  #8 (line in Coconut source)
from prelude.Copilot.Language.Operators import local  #8 (line in Coconut source)
from prelude.Copilot.Language.Operators import mux  #8 (line in Coconut source)
from prelude.Copilot.Language.Operators import Stream  #8 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U7c_U7c  #8 (line in Coconut source)
from prelude.Data.Word import Word32  #16 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #19 (line in Coconut source)

@_coconut_tco  #23 (line in Coconut source)
def majority(votes: _coconut.typing.Sequence[Stream[_coconut_typevar_A_0]]) -> Stream[_coconut_typevar_A_0]:  #19 (line in Coconut source)
    """
    majority :: (Eq a, Typed a) => [Stream a] -> Stream a
    -- what more than half of the streams have, if there's such a value, or any one of theirs
    """  #23 (line in Coconut source)
    if votes:  #24 (line in Coconut source)
        return _coconut_tail_call_of(_majority)(votes[1:], votes[0], constW32(1))  #24 (line in Coconut source)
    return _coconut_tail_call_of(badUsage)(  #24 (line in Coconut source)
        "majority: empty list not allowed")  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(majority)  #19 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def _majority(votes: _coconut.typing.Sequence[Stream[T.Any]], candidate: Stream[T.Any], counted: Stream[Word32]) -> Stream[T.Any]:  #29 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((votes,)))  #35 (line in Coconut source)
        if _coconut.isinstance(votes, _coconut.abc.Sequence) and not _coconut.isinstance(votes, (_coconut.str, _coconut.bytes)) and _coconut.len(votes) == 0:  #35 (line in Coconut source)
            return candidate  #35 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((votes,)))  #36 (line in Coconut source)
        if _coconut.isinstance(votes, _coconut.abc.Sequence) and not _coconut.isinstance(votes, (_coconut.str, _coconut.bytes)) and _coconut.len(votes) >= 1:  #36 (line in Coconut source)
            x = votes[0]  # pyright: ignore[reportGeneralTypeIssues]  #36 (line in Coconut source)
            rest = _coconut.list(votes)[1:]  #36 (line in Coconut source)
            return local(counted == 0, lambda zero: local(  #36 (line in Coconut source)
                mux(zero, x, candidate),  #37 (line in Coconut source)
                lambda chosen: chosen if not rest else local(  #38 (line in Coconut source)
                    mux((_coconut_op_U7c_U7c)(zero, (x == candidate)), counted + 1, counted - 1),  #39 (line in Coconut source)
                    lambda now: _majority(rest, chosen, now))))  #40 (line in Coconut source)


        raise _coconut.NotImplementedError  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    @_coconut_match_params('1 votes, candidate, counted', {"votes": '_coconut.typing.Sequence[Stream[T.Any]]', "candidate": 'Stream[T.Any]', "counted": 'Stream[Word32]', "return": 'Stream[T.Any]'})  #29 (line in Coconut source)
    def _majority(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
        if not _coconut_match_check_0:  #35 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("candidate" not in _coconut_match_kwargs):  #35 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #35 (line in Coconut source)
                _coconut_match_set_name_candidate = _coconut_match_args[1]  #35 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #35 (line in Coconut source)
                    if not _coconut_match_kwargs:  #35 (line in Coconut source)
                        _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                candidate = _coconut_match_set_name_candidate  #35 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #35 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], candidate, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #35 (line in Coconut source)

                return candidate  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("candidate" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("counted" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #36 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("candidate")  #36 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("counted")  #36 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) >= 1):  #36 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #36 (line in Coconut source)
                    _coconut_match_set_name_candidate = _coconut_match_temp_2  #36 (line in Coconut source)
                    _coconut_match_set_name_counted = _coconut_match_temp_3  #36 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.list(_coconut_match_temp_1)[1:]  #36 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_4  #36 (line in Coconut source)
                    if not _coconut_match_kwargs:  #36 (line in Coconut source)
                        _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                x = _coconut_match_set_name_x  #36 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #36 (line in Coconut source)
                candidate = _coconut_match_set_name_candidate  #36 (line in Coconut source)
                counted = _coconut_match_set_name_counted  #36 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #36 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x] + rest, candidate, counted)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #36 (line in Coconut source)

                return _coconut_tail_call_of(local)(counted == 0, lambda zero: local(  #36 (line in Coconut source)
                    mux(zero, x, candidate),  #37 (line in Coconut source)
                    lambda chosen: chosen if not rest else local(  #38 (line in Coconut source)
                        mux((_coconut_op_U7c_U7c)(zero, (x == candidate)), counted + 1, counted - 1),  #39 (line in Coconut source)
                        lambda now: _majority(rest, chosen, now))))  #40 (line in Coconut source)



        if _coconut_match_check_0 is False:  #29 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _majority', _coconut_match_args, _coconut_match_kwargs)  #29 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def aMajority(votes: _coconut.typing.Sequence[Stream[_coconut_typevar_A_1]], candidate: Stream[_coconut_typevar_A_1]) -> Stream[bool]:  #45 (line in Coconut source)
    """
    aMajority :: (Eq a, Typed a) => [Stream a] -> Stream a -> Stream Bool
    -- whether more than half of the streams have this
    """  #49 (line in Coconut source)
    if votes:  #50 (line in Coconut source)
        return _votes(constant(Word32(0)), votes, candidate) * 2 > len(votes)  #50 (line in Coconut source)
    return _coconut_tail_call_of(badUsage)(  #50 (line in Coconut source)
        "aMajority: empty list not allowed")  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aMajority)  #45 (line in Coconut source)


if TYPE_CHECKING:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def _votes(counted: Stream[Word32], votes: _coconut.typing.Sequence[Stream[T.Any]], candidate: Stream[T.Any]) -> Stream[Word32]:  #55 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((votes,)))  #61 (line in Coconut source)
        if _coconut.isinstance(votes, _coconut.abc.Sequence) and not _coconut.isinstance(votes, (_coconut.str, _coconut.bytes)) and _coconut.len(votes) == 0:  #61 (line in Coconut source)
            return counted  #61 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((votes,)))  #62 (line in Coconut source)
        if _coconut.isinstance(votes, _coconut.abc.Sequence) and not _coconut.isinstance(votes, (_coconut.str, _coconut.bytes)) and _coconut.len(votes) >= 1:  #62 (line in Coconut source)
            x = votes[0]  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
            rest = _coconut.list(votes)[1:]  #62 (line in Coconut source)
            return local(  #62 (line in Coconut source)
                mux(x == candidate, counted + 1, counted), lambda now: _votes(now, rest, candidate))  #63 (line in Coconut source)


        raise _coconut.NotImplementedError  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('2 counted, votes, candidate', {"counted": 'Stream[Word32]', "votes": '_coconut.typing.Sequence[Stream[T.Any]]', "candidate": 'Stream[T.Any]', "return": 'Stream[Word32]'})  #55 (line in Coconut source)
    def _votes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        if not _coconut_match_check_1:  #61 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("counted" not in _coconut_match_kwargs):  #61 (line in Coconut source)
                _coconut_match_set_name_counted = _coconut_match_args[0]  #61 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #61 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 0):  #61 (line in Coconut source)
                    if not _coconut_match_kwargs:  #61 (line in Coconut source)
                        _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                counted = _coconut_match_set_name_counted  #61 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #61 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(counted, [], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #61 (line in Coconut source)

                return counted  #61 (line in Coconut source)

        if not _coconut_match_check_1:  #62 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("counted" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("candidate" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_set_name_counted = _coconut_match_args[0]  #62 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #62 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("candidate")  #62 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) >= 1):  #62 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6[0]  #62 (line in Coconut source)
                    _coconut_match_set_name_candidate = _coconut_match_temp_7  #62 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut.list(_coconut_match_temp_6)[1:]  #62 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_8  #62 (line in Coconut source)
                    if not _coconut_match_kwargs:  #62 (line in Coconut source)
                        _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                counted = _coconut_match_set_name_counted  #62 (line in Coconut source)
                x = _coconut_match_set_name_x  #62 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #62 (line in Coconut source)
                candidate = _coconut_match_set_name_candidate  #62 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #62 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(counted, [x] + rest, candidate)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #62 (line in Coconut source)

                return _coconut_tail_call_of(local)(  #62 (line in Coconut source)
                    mux(x == candidate, counted + 1, counted), lambda now: _votes(now, rest, candidate))  #63 (line in Coconut source)



        if _coconut_match_check_1 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _votes', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




__all__ = [  #67 (line in Coconut source)
    "aMajority",  #68 (line in Coconut source)
    "majority"]  #69 (line in Coconut source)
