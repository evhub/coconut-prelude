#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x301ceb39

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/Ginger/Run/FuncUtils.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Ginger.Run.FuncUtils: making functions that templates can call, and
getting at their arguments.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #9 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #10 (line in Coconut source)
from prelude.Text.Ginger.GVal import Arguments  #11 (line in Coconut source)
from prelude.Text.Ginger.GVal import GVal  #11 (line in Coconut source)
from prelude.Text.Ginger.GVal import null  #11 (line in Coconut source)
from prelude.Text.Ginger.GVal import toGVal  #11 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import _Pure  # NOQA (private)  #12 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import ArgumentsError  # NOQA (private)  #12 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import NotAFunctionError  # NOQA (private)  #12 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import Run  # NOQA (private)  #12 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import throwHere  # NOQA (private)  #12 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import warn  # NOQA (private)  #12 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def _called(func: GVal, args: Arguments) -> Run[GVal]:  #22 (line in Coconut source)
    """What a function gives for some arguments."""  #23 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(throwHere(NotAFunctionError()), lambda f: f(args), func.asFunction)  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_called)  #22 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def _warned(taken: str, given: str, result: GVal) -> Run[GVal]:  #27 (line in Coconut source)
    return _coconut_tail_call_of(warn(ArgumentsError(  #28 (line in Coconut source)
        nothing, f"expected exactly {taken} ({given} given)"  #29 (line in Coconut source)
        )).__bind__)(lambda _: _Pure(result))  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_warned)  #27 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def unaryFunc(func: _coconut.typing.Callable[[GVal], GVal], args: Arguments) -> Run[GVal]:  #33 (line in Coconut source)
        """
    unaryFunc :: Monad m => (GVal (Run p m h) -> GVal (Run p m h)) -> Function (Run p m h)
    -- a function of one argument, which warns if it gets any other number of
    --  them
    """  #33 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #40 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 0:  #40 (line in Coconut source)
            return _warned("one argument", "zero", null)  #40 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #41 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1 and _coconut.bool():  #41 (line in Coconut source)
            _coconut_case_item_0 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #41 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #41 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)
            return _Pure(func(_coconut_case_x_0))  #41 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #42 (line in Coconut source)
        _coconut_case_item_1 = args  #42 (line in Coconut source)
        if _coconut.bool():  #42 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #42 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #42 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #42 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #42 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)
            return _warned("one argument", "more", func(_coconut_case_x_1))  #42 (line in Coconut source)


        raise _coconut.NotImplementedError  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    @_coconut_match_params('2 func, args', {"func": '_coconut.typing.Callable[[GVal], GVal]', "args": 'Arguments', "return": 'Run[GVal]'})  #33 (line in Coconut source)
    def unaryFunc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)
        """
    unaryFunc :: Monad m => (GVal (Run p m h) -> GVal (Run p m h)) -> Function (Run p m h)
    -- a function of one argument, which warns if it gets any other number of
    --  them
    """  #33 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if not TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #40 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #40 (line in Coconut source)
                if _coconut_match_args_len == 2:  #40 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #40 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #40 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #40 (line in Coconut source)

                    return _coconut_tail_call_of(_warned)("one argument", "zero", null)  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #41 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #41 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #41 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #41 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 1):  #41 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #41 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #41 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[1]  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_0 = True  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    func = _coconut_match_set_name_func  #41 (line in Coconut source)
                    x = _coconut_match_set_name_x  #41 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #41 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [(_, x)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #41 (line in Coconut source)

                    return _coconut_tail_call_of(_Pure)(func(x))  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #42 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #42 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #42 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut.list(_coconut_match_args[1]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #42 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_3) >= 1:  #42 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #42 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #42 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_4[1]  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                func = _coconut_match_set_name_func  #42 (line in Coconut source)
                x = _coconut_match_set_name_x  #42 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #42 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [(_, x), *_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #42 (line in Coconut source)

                return _coconut_tail_call_of(_warned)("one argument", "more", func(x))  #42 (line in Coconut source)



        if _coconut_match_check_0 is False:  #33 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unaryFunc', _coconut_match_args, _coconut_match_kwargs)  #33 (line in Coconut source)




if TYPE_CHECKING:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def binaryFunc(func: _coconut.typing.Callable[[GVal, GVal], GVal], args: Arguments) -> Run[GVal]:  #45 (line in Coconut source)
        """
    binaryFunc :: Monad m => (GVal (Run p m h) -> GVal (Run p m h) -> GVal (Run p m h)) -> Function (Run p m h)
    """  #45 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #50 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 0:  #50 (line in Coconut source)
            return _warned("two arguments", "zero", null)  #50 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #51 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1:  #51 (line in Coconut source)
            return _warned("two arguments", "one", null)  #51 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #52 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 2 and _coconut.bool():  #52 (line in Coconut source)
            _coconut_case_item_3 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #52 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #52 (line in Coconut source)
            _coconut_case_item_4 = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #52 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #52 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
            _coconut_case_y_0 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
            return _Pure(func(_coconut_case_x_2, _coconut_case_y_0))  #52 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #53 (line in Coconut source)
        _coconut_case_item_5 = args  #53 (line in Coconut source)
        if _coconut.bool():  #53 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #53 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) >= 2  #53 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #53 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #53 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #53 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #53 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            _coconut_case_y_1 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            return _warned("two arguments", "more", func(_coconut_case_x_3, _coconut_case_y_1))  #53 (line in Coconut source)


        raise _coconut.NotImplementedError  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('2 func, args', {"func": '_coconut.typing.Callable[[GVal, GVal], GVal]', "args": 'Arguments', "return": 'Run[GVal]'})  #45 (line in Coconut source)
    def binaryFunc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)
        """
    binaryFunc :: Monad m => (GVal (Run p m h) -> GVal (Run p m h) -> GVal (Run p m h)) -> Function (Run p m h)
    """  #45 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        if not _coconut_match_check_1:  #50 (line in Coconut source)
            if not TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #50 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #50 (line in Coconut source)
                if _coconut_match_args_len == 2:  #50 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #50 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 0):  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_1 = True  #50 (line in Coconut source)
                if _coconut_match_check_1:  #50 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #50 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)

                    return _coconut_tail_call_of(_warned)("two arguments", "zero", null)  #50 (line in Coconut source)

        if not _coconut_match_check_1:  #51 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #51 (line in Coconut source)
                if _coconut_match_args_len == 2:  #51 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #51 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 1):  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_1 = True  #51 (line in Coconut source)
                if _coconut_match_check_1:  #51 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #51 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)

                    return _coconut_tail_call_of(_warned)("two arguments", "one", null)  #51 (line in Coconut source)

        if not _coconut_match_check_1:  #52 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #52 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #52 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #52 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #52 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #52 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7[1]  #52 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2) and ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2):  #52 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8[1]  #52 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_9[1]  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_1 = True  #52 (line in Coconut source)
                if _coconut_match_check_1:  #52 (line in Coconut source)
                    func = _coconut_match_set_name_func  #52 (line in Coconut source)
                    x = _coconut_match_set_name_x  #52 (line in Coconut source)
                    y = _coconut_match_set_name_y  #52 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #52 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [(_, x), (_, y)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #52 (line in Coconut source)

                    return _coconut_tail_call_of(_Pure)(func(x, y))  #52 (line in Coconut source)

        if not _coconut_match_check_1:  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #53 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #53 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut.list(_coconut_match_args[1]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #53 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_10) >= 2:  #53 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[0]  #53 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10[1]  #53 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2) and ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2):  #53 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_11[1]  #53 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_12[1]  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_1 = True  #53 (line in Coconut source)
            if _coconut_match_check_1:  #53 (line in Coconut source)
                func = _coconut_match_set_name_func  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)
                y = _coconut_match_set_name_y  #53 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #53 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [(_, x), (_, y), *_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #53 (line in Coconut source)

                return _coconut_tail_call_of(_warned)("two arguments", "more", func(x, y))  #53 (line in Coconut source)



        if _coconut_match_check_1 is False:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def binaryFunc', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #56 (line in Coconut source)

def ignoreArgNames(func: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_A_0]], _coconut_typevar_B_0]) -> _coconut.typing.Callable[[_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_0])]], _coconut_typevar_B_0]:  #56 (line in Coconut source)
    """
    ignoreArgNames :: ([a] -> b) -> ([(c, a)] -> b)
    """  #59 (line in Coconut source)
    return lambda args: func([x for _, x in args])  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreArgNames)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def variadicNumericFunc(  #63 (line in Coconut source)
    zero: int,  #64 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Sequence[Scientific]], T.Any],  #65 (line in Coconut source)
    args: Arguments  #66 (line in Coconut source)
    ) -> Run[GVal]:  #67 (line in Coconut source)
    """
    variadicNumericFunc :: Monad m => Scientific -> ([Scientific] -> Scientific) -> Function (Run p m h)
    -- a function of any number of numbers, where whatever isn't one is zero
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(_Pure)(toGVal(func([fromMaybe(Scientific(zero), x.asNumber) for _, x in args])))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variadicNumericFunc)  #63 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def unaryNumericFunc(  #75 (line in Coconut source)
    zero: int,  #76 (line in Coconut source)
    func: _coconut.typing.Callable[[Scientific], T.Any],  #77 (line in Coconut source)
    args: Arguments  #78 (line in Coconut source)
    ) -> Run[GVal]:  #79 (line in Coconut source)
    """
    unaryNumericFunc :: Monad m => Scientific -> (Scientific -> Scientific) -> Function (Run p m h)
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(_Pure)(toGVal(func(  #83 (line in Coconut source)
        fromMaybe(Scientific(zero), args[0][1].asNumber) if args else Scientific(0))))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unaryNumericFunc)  #75 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def variadicStringFunc(func: _coconut.typing.Callable[[_coconut.typing.Sequence[str]], str], args: Arguments) -> Run[GVal]:  #88 (line in Coconut source)
    """
    variadicStringFunc :: Monad m => ([Text] -> Text) -> Function (Run p m h)
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(_Pure)(toGVal(func([x.asText for _, x in args])))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variadicStringFunc)  #88 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #95 (line in Coconut source)

def extractArgs(  #95 (line in Coconut source)
    names: _coconut.typing.Sequence[str],  #96 (line in Coconut source)
    args: _coconut.typing.Sequence[(_coconut.typing.Tuple[Maybe[str], _coconut_typevar_A_1])]) -> (  #97 (line in Coconut source)
    _coconut.typing.Tuple[T.Dict[str, _coconut_typevar_A_1], T.List[_coconut_typevar_A_1], T.Dict[str, _coconut_typevar_A_1], T.List[str]]):  #98 (line in Coconut source)
    """
    extractArgs :: [Text] -> [(Maybe Text, a)] -> (HashMap Text a, [a], HashMap Text a, [Text])
    -- the parameters that have arguments, the arguments that are left,
    --  without names and with them, and the parameters that have none. The
    --  first arguments go by their places, until there's one with another
    --  name than the parameter in its place.
    """  #105 (line in Coconut source)
    _coconut_where_fitting_0 = [  #112 (line in Coconut source)
        (name, x) for name, (own, x) in takewhile(  #113 (line in Coconut source)
            lambda pair: pair[1][0] in (nothing, Just(pair[0])), zip(names, args))]  #114 (line in Coconut source)
    _coconut_where_by_place_0 = dict(_coconut_where_fitting_0)  #117 (line in Coconut source)
    _coconut_where_rest_0 = args[len(_coconut_where_fitting_0):]  #118 (line in Coconut source)
    # (the first one with a name is the one)
    _coconut_where_named_0 = {name.x: x for name, x in reversed(_coconut_where_rest_0) if (isinstance)(name, Just)}  #120 (line in Coconut source)
    _coconut_where_by_name_0 = {name: _coconut_where_named_0[name] for name in names[len(_coconut_where_fitting_0):] if name in _coconut_where_named_0}  #121 (line in Coconut source)


    return ({**_coconut_where_by_place_0, **_coconut_where_by_name_0},  #106 (line in Coconut source)
        [x for name, x in _coconut_where_rest_0 if not (isinstance)(name, Just)],  #108 (line in Coconut source)
        {name: x for name, x in _coconut_where_named_0.items() if name not in _coconut_where_by_name_0},  #109 (line in Coconut source)
        [name for name in names if name not in _coconut_where_by_place_0 and name not in _coconut_where_by_name_0])  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractArgs)  #95 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #124 (line in Coconut source)
if TYPE_CHECKING:  #124 (line in Coconut source)
    _Unmatched = _coconut.TypeAliasType("_Unmatched", '(_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_2], T.Mapping[str, _coconut_typevar_A_2], _coconut.typing.Sequence[str]])', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    _Unmatched = _coconut_type_alias('_Unmatched', '(_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_2], T.Mapping[str, _coconut_typevar_A_2], _coconut.typing.Sequence[str]])', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #124 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def extractArgsT(  #127 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Sequence[Maybe[_coconut_typevar_A_3]]], _coconut_typevar_B_1],  #128 (line in Coconut source)
    names: _coconut.typing.Sequence[str],  #129 (line in Coconut source)
    args: _coconut.typing.Sequence[(_coconut.typing.Tuple[Maybe[str], _coconut_typevar_A_3])]  #130 (line in Coconut source)
    ) -> Either[_Unmatched[_coconut_typevar_A_3], _coconut_typevar_B_1]:  #131 (line in Coconut source)
    """
    extractArgsT :: ([Maybe a] -> b) -> [Text] -> [(Maybe Text, a)] -> Either ([a], HashMap Text a, [Text]) b
    -- what a function makes of the arguments of some parameters, if there
    --  aren't any others
    """  #136 (line in Coconut source)
    _coconut_where_known_0, _coconut_where_free_0, _coconut_where_free_named_0, _coconut_where_unmatched_0 = extractArgs(names, args)  #140 (line in Coconut source)


    if _coconut_where_free_0 or _coconut_where_free_named_0:  #137 (line in Coconut source)
        return _coconut_tail_call_of(Left)((_coconut_where_free_0, _coconut_where_free_named_0, _coconut_where_unmatched_0))  #137 (line in Coconut source)
    return _coconut_tail_call_of(Right)(  #137 (line in Coconut source)
        func([Just(_coconut_where_known_0[name]) if name in _coconut_where_known_0 else nothing for name in names]))  #138 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractArgsT)  #127 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def extractArgsL(  #143 (line in Coconut source)
    names: _coconut.typing.Sequence[str],  #144 (line in Coconut source)
    args: _coconut.typing.Sequence[(_coconut.typing.Tuple[Maybe[str], _coconut_typevar_A_4])]  #145 (line in Coconut source)
    ) -> Either[_Unmatched[_coconut_typevar_A_4], _coconut.typing.Sequence[Maybe[_coconut_typevar_A_4]]]:  #146 (line in Coconut source)
    """
    extractArgsL :: [Text] -> [(Maybe Text, a)] -> Either ([a], HashMap Text a, [Text]) [Maybe a]
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(extractArgsT)(ident, names, args)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractArgsL)  #143 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def extractArgsDefL(  #153 (line in Coconut source)
    spec: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut_typevar_A_5])],  #154 (line in Coconut source)
    args: _coconut.typing.Sequence[(_coconut.typing.Tuple[Maybe[str], _coconut_typevar_A_5])]  #155 (line in Coconut source)
    ) -> Either[_Unmatched[_coconut_typevar_A_5], _coconut.typing.Sequence[_coconut_typevar_A_5]]:  #156 (line in Coconut source)
    """
    extractArgsDefL :: [(Text, a)] -> [(Maybe Text, a)] -> Either ([a], HashMap Text a, [Text]) [a]
    -- the arguments of some parameters, with a default for each
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(extractArgsL([name for name, _ in spec], args).__fmap__)(_coconut_partial(  #161 (line in Coconut source)
        injectDefaults, [default for _, default in spec]))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractArgsDefL)  #153 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #166 (line in Coconut source)

def injectDefaults(defaults: _coconut.typing.Sequence[_coconut_typevar_A_6], xs: _coconut.typing.Sequence[Maybe[_coconut_typevar_A_6]]) -> _coconut.typing.Sequence[_coconut_typevar_A_6]:  #166 (line in Coconut source)
    """
    injectDefaults :: [a] -> [Maybe a] -> [a]
    """  #169 (line in Coconut source)
    return [*map(fromMaybe, defaults, xs),]  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(injectDefaults)  #166 (line in Coconut source)


__all__ = [  #173 (line in Coconut source)
    "binaryFunc",  #174 (line in Coconut source)
    "extractArgs",  #175 (line in Coconut source)
    "extractArgsDefL",  #176 (line in Coconut source)
    "extractArgsL",  #177 (line in Coconut source)
    "extractArgsT",  #178 (line in Coconut source)
    "ignoreArgNames",  #179 (line in Coconut source)
    "injectDefaults",  #180 (line in Coconut source)
    "unaryFunc",  #181 (line in Coconut source)
    "unaryNumericFunc",  #182 (line in Coconut source)
    "variadicNumericFunc",  #183 (line in Coconut source)
    "variadicStringFunc"]  #184 (line in Coconut source)
