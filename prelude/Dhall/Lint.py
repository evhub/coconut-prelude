#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd22c86d6

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Dhall/Lint.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Dhall.Lint (the dhall package): improvements to an expression that don't change
what it is.

    lint(exprFromText("(input)", "let x = 1 let y = 2 in y").x)       # let y = 2 in y

Each function takes an expression that's been parsed, and is Just what it's
better as, if the improvement is one for the outside of that expression.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Dhall.Syntax import App  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Assert  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Builtin  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Embed  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Expr  #12 (line in Coconut source)
from prelude.Dhall.Syntax import freeIn  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Import  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Let  #12 (line in Coconut source)
from prelude.Dhall.Syntax import ListLit  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Local  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Op  #12 (line in Coconut source)
from prelude.Dhall.Syntax import overSubExpressions  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Record  #12 (line in Coconut source)
from prelude.Dhall.Syntax import RecordLit  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Remote  #12 (line in Coconut source)
from prelude.Dhall.Syntax import shift  #12 (line in Coconut source)
from prelude.Dhall.Syntax import shallowDenote  #12 (line in Coconut source)
from prelude.Dhall.Syntax import subExpressions  #12 (line in Coconut source)
from prelude.Dhall.Syntax import TextLit  #12 (line in Coconut source)
from prelude.Dhall.Syntax import ToMap  #12 (line in Coconut source)


@_coconut_tco  #18 (line in Coconut source)
def lint(e: Expr) -> Expr:  #18 (line in Coconut source)
    """
    lint :: Eq s => Expr s Import -> Expr s Import
    -- does all of the improvements but useToMap, everywhere
    """  #22 (line in Coconut source)
    return _coconut_tail_call_of(rewritten)([fixAssert, removeUnusedBindings, fixParentPath, addPreludeExtensions], overSubExpressions(lint, e))  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lint)  #18 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def rewritten(rules: _coconut.typing.Sequence[(_coconut.typing.Callable[[Expr], Maybe[Expr]])], e: Expr) -> Expr:  #26 (line in Coconut source)
    """An expression, whose parts have been rewritten already, with the first rule that applies, until none does."""  #27 (line in Coconut source)
    while True:  #26 (line in Coconut source)
        better = next((new.x for rule in rules for new in [rule(e),] if (isinstance)(new, Just)), None)  #28 (line in Coconut source)
        if better is None:  #29 (line in Coconut source)
            return e  #29 (line in Coconut source)
        try:  #29 (line in Coconut source)
            _coconut_tre_check_0 = rewritten is _coconut_recursive_func_0  #29 (line in Coconut source)
        except _coconut.NameError:  #29 (line in Coconut source)
            _coconut_tre_check_0 = False  #29 (line in Coconut source)
        if _coconut_tre_check_0:  #29 (line in Coconut source)
            (rules, e,) = (rules, overSubExpressions(_coconut_partial(rewritten, rules), better),)  #29 (line in Coconut source)
            continue  #29 (line in Coconut source)
        else:  #29 (line in Coconut source)
            return _coconut_tail_call_of(rewritten)(rules, overSubExpressions(_coconut_partial(rewritten, rules), better))  #29 (line in Coconut source)
        return None  #26 (line in Coconut source)


_coconut_recursive_func_0 = rewritten  #26 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewritten)  #26 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def removeUnusedBindings(e: Expr) -> Maybe[Expr]:  #32 (line in Coconut source)
        """
    removeUnusedBindings :: Eq a => Expr s a -> Maybe (Expr s a)
    -- without a let whose name isn't used, unless it has an assert
    """  #32 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Let, 'Let', 4)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        if _coconut.isinstance(e, Let):  #38 (line in Coconut source)
            name = _coconut.fields_of(Let)(e)[0]  #38 (line in Coconut source)
            value = _coconut.fields_of(Let)(e)[2]  #38 (line in Coconut source)
            body = _coconut.fields_of(Let)(e)[3]  #38 (line in Coconut source)
            if not freeIn(name, 0, body) and not isOrContainsAssert(value):  #38 (line in Coconut source)
                return Just(shift(-1, name, 0, body))  #39 (line in Coconut source)
        return nothing  #40 (line in Coconut source)


else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": 'Maybe[Expr]'})  #36 (line in Coconut source)
    def removeUnusedBindings(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """
    removeUnusedBindings :: Eq a => Expr s a -> Maybe (Expr s a)
    -- without a let whose name isn't used, unless it has an assert
    """  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Let):  #38 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Let, 'Let', 4)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #38 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_1[0]  #38 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_1[2]  #38 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_1[3]  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                name = _coconut_match_set_name_name  #38 (line in Coconut source)
                value = _coconut_match_set_name_value  #38 (line in Coconut source)
                body = _coconut_match_set_name_body  #38 (line in Coconut source)
                if not freeIn(name, 0, body) and not isOrContainsAssert(value):  #38 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(shift(-1, name, 0, body))  #39 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut_match_check_0 = False  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)

                return nothing  #40 (line in Coconut source)



        if _coconut_match_check_0 is False:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def removeUnusedBindings:', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




def isOrContainsAssert(e: Expr) -> bool:  #43 (line in Coconut source)
    """
    isOrContainsAssert :: Expr s a -> Bool
    """  #46 (line in Coconut source)
    return (isinstance)(e, Assert) or any(map(isOrContainsAssert, subExpressions(e)))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOrContainsAssert)  #43 (line in Coconut source)


if TYPE_CHECKING:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def fixAssert(e: Expr) -> Maybe[Expr]:  #50 (line in Coconut source)
        """
    fixAssert :: Expr s a -> Maybe (Expr s a)
    -- an equivalence that's in a let, or that a let is of, as an assertion
    """  #50 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Let, 'Let', 4)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        if _coconut.isinstance(e, Let):  #57 (line in Coconut source)
            name = _coconut.fields_of(Let)(e)[0]  #57 (line in Coconut source)
            tp = _coconut.fields_of(Let)(e)[1]  #57 (line in Coconut source)
            value = _coconut.fields_of(Let)(e)[2]  #57 (line in Coconut source)
            body = _coconut.fields_of(Let)(e)[3]  #57 (line in Coconut source)
            return (Just(Let(name, tp, Assert(value), body)) if _is_equivalence(value)  #57 (line in Coconut source)
                else Just(Let(name, tp, value, Assert(body))) if _is_equivalence(body)  #58 (line in Coconut source)
                else nothing)  #59 (line in Coconut source)
        return nothing  #61 (line in Coconut source)


else:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": 'Maybe[Expr]'})  #54 (line in Coconut source)
    def fixAssert(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)
        """
    fixAssert :: Expr s a -> Maybe (Expr s a)
    -- an equivalence that's in a let, or that a let is of, as an assertion
    """  #50 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        if not _coconut_match_check_1:  #56 (line in Coconut source)
            if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Let):  #56 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Let, 'Let', 4)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #56 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[0]  #56 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_3[1]  #56 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_3[2]  #56 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_3[3]  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                name = _coconut_match_set_name_name  #56 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #56 (line in Coconut source)
                value = _coconut_match_set_name_value  #56 (line in Coconut source)
                body = _coconut_match_set_name_body  #56 (line in Coconut source)

                if _is_equivalence(value):  #57 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(Let(name, tp, Assert(value), body))  #57 (line in Coconut source)
                if _is_equivalence(body):  #58 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(Let(name, tp, value, Assert(body)))  #58 (line in Coconut source)
                return nothing  #59 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)

                return nothing  #61 (line in Coconut source)



        if _coconut_match_check_1 is False:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fixAssert:', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




def _is_equivalence(e: Expr) -> bool:  #64 (line in Coconut source)
    _coconut_case_match_to_0 = shallowDenote(e)  #65 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Op):  #66 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Op, 'Op', 3)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_4[0] == "==="):  #66 (line in Coconut source)
            _coconut_case_match_check_0 = True  #66 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
        return True  #66 (line in Coconut source)
    return False  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_equivalence)  #64 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def fixParentPath(e: Expr) -> Maybe[Expr]:  #70 (line in Coconut source)
        """
    fixParentPath :: Expr s Import -> Maybe (Expr s Import)
    -- ./../x as ../x
    """  #70 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Embed, 'Embed', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Import, 'Import', 3)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Local, 'Local', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        if _coconut.isinstance(e, Embed) and _coconut.bool():  #77 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Embed)(e)[0]  #77 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Import)  #77 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Import)(_coconut_case_item_0)[0]  #77 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Local)  #77 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(Local)(_coconut_case_item_1)[0]  #77 (line in Coconut source)
            assert _coconut_case_item_2 == "."  #77 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(Local)(_coconut_case_item_1)[1]  #76 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #76 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #76 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)
            assert _coconut_case_item_4 == ".."  #77 (line in Coconut source)
            path = _coconut.list(_coconut_case_item_3)[1:]  #77 (line in Coconut source)
            hash_ = _coconut.fields_of(Import)(_coconut_case_item_0)[1]  #77 (line in Coconut source)
            mode = _coconut.fields_of(Import)(_coconut_case_item_0)[2]  #77 (line in Coconut source)
            if path:  #77 (line in Coconut source)
                return Just(Embed(Import(Local("..", tuple(path)), hash_, mode)))  #78 (line in Coconut source)
        return nothing  #79 (line in Coconut source)


else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": 'Maybe[Expr]'})  #74 (line in Coconut source)
    def fixParentPath(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """
    fixParentPath :: Expr s Import -> Maybe (Expr s Import)
    -- ./../x as ../x
    """  #70 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        if not _coconut_match_check_2:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Embed):  #76 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Embed, 'Embed', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #76 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #76 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, Import):  #76 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Import, 'Import', 3)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                            if _coconut_match_temp_8 is not None:  #76 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_temp_8[0]  #76 (line in Coconut source)
                                _coconut_match_set_name_hash_ = _coconut_match_temp_8[1]  #76 (line in Coconut source)
                                _coconut_match_set_name_mode = _coconut_match_temp_8[2]  #76 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_9, Local):  #76 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Local, 'Local', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_10[0] ==  #76 (line in Coconut source)
                                        ".") and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_10[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10[1], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_10[1], _coconut.abc.Iterable))):  #77 (line in Coconut source)
                                        _coconut_match_temp_11 = _coconut.list(_coconut_match_temp_10[1])  #76 (line in Coconut source)
                                        if (_coconut.len(_coconut_match_temp_11) >= 1) and (_coconut_match_temp_11[0] == ".."):  #76 (line in Coconut source)
                                            _coconut_match_temp_12 = _coconut_match_temp_11[1:]  #76 (line in Coconut source)
                                            _coconut_match_set_name_path = _coconut_match_temp_12  #76 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                                _coconut_match_check_2 = True  #76 (line in Coconut source)
            if _coconut_match_check_2:  #76 (line in Coconut source)
                path = _coconut_match_set_name_path  #76 (line in Coconut source)
                hash_ = _coconut_match_set_name_hash_  #76 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #76 (line in Coconut source)
                if path:  #77 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_10[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_10[1], _coconut.str_like_types))):  #76 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def fixParentPath:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Embed(Import(Local("..", tuple(path)), hash_, mode)))  #78 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut_match_check_2 = False  #76 (line in Coconut source)

        if not _coconut_match_check_2:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_2 = True  #79 (line in Coconut source)
            if _coconut_match_check_2:  #79 (line in Coconut source)

                return nothing  #79 (line in Coconut source)



        if _coconut_match_check_2 is False:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fixParentPath:', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)




if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def addPreludeExtensions(e: Expr) -> Maybe[Expr]:  #82 (line in Coconut source)
        """
    addPreludeExtensions :: Expr s Import -> Maybe (Expr s Import)
    -- the URLs of the Prelude's files with their extension
    """  #82 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Embed, 'Embed', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Import, 'Import', 3)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Remote, 'Remote', 5)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        if _coconut.isinstance(e, Embed) and _coconut.bool():  #89 (line in Coconut source)
            url = _coconut_sentinel  #88 (line in Coconut source)
            _coconut_case_item_5 = _coconut.fields_of(Embed)(e)[0]  #89 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Import)  #89 (line in Coconut source)
            _coconut_case_item_6 = _coconut.fields_of(Import)(_coconut_case_item_5)[0]  #89 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Remote)  #89 (line in Coconut source)
            _coconut_case_item_7 = _coconut.fields_of(Remote)(_coconut_case_item_6)[1]  #89 (line in Coconut source)
            assert _coconut_case_item_7 == "prelude.dhall-lang.org"  #89 (line in Coconut source)
            _coconut_case_item_8 = _coconut.fields_of(Remote)(_coconut_case_item_6)[2]  #89 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #88 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) >= 1  #88 (line in Coconut source)
            file = _coconut_case_item_8[-1]  # pyright: ignore[reportGeneralTypeIssues]  #88 (line in Coconut source)
            path = _coconut.list(_coconut_case_item_8)[0:-1]  #89 (line in Coconut source)
            hash_ = _coconut.fields_of(Import)(_coconut_case_item_5)[1]  #89 (line in Coconut source)
            mode = _coconut.fields_of(Import)(_coconut_case_item_5)[2]  #89 (line in Coconut source)
            if not file.endswith(".dhall"):  #90 (line in Coconut source)
                return Just(Embed(Import(url._replace(path=(*path, file + ".dhall")), hash_, mode)))  #92 (line in Coconut source)
        return nothing  #93 (line in Coconut source)


else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": 'Maybe[Expr]'})  #86 (line in Coconut source)
    def addPreludeExtensions(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """
    addPreludeExtensions :: Expr s Import -> Maybe (Expr s Import)
    -- the URLs of the Prelude's files with their extension
    """  #82 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        if not _coconut_match_check_3:  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Embed):  #88 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Embed, 'Embed', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #88 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14[0]  #88 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_15, Import):  #88 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Import, 'Import', 3)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #88 (line in Coconut source)
                                _coconut_match_set_name_url = _coconut_match_temp_16[0]  #88 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_temp_16[0]  #88 (line in Coconut source)
                                _coconut_match_set_name_hash_ = _coconut_match_temp_16[1]  #88 (line in Coconut source)
                                _coconut_match_set_name_mode = _coconut_match_temp_16[2]  #88 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_17, Remote):  #88 (line in Coconut source)
                                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Remote, 'Remote', 5)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                                    if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_18[1] ==  #88 (line in Coconut source)
                                        "prelude.dhall-lang.org") and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_18[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18[2], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_18[2], _coconut.abc.Iterable))):  #89 (line in Coconut source)
                                        _coconut_match_temp_19 = _coconut.list(_coconut_match_temp_18[2])  #88 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_19) >= 1:  #88 (line in Coconut source)
                                            _coconut_match_set_name_file = _coconut_match_temp_19[-1]  #88 (line in Coconut source)
                                            _coconut_match_temp_20 = _coconut_match_temp_19[:-1]  #88 (line in Coconut source)
                                            _coconut_match_set_name_path = _coconut_match_temp_20  #88 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                                _coconut_match_check_3 = True  #88 (line in Coconut source)
            if _coconut_match_check_3:  #88 (line in Coconut source)
                url = _coconut_match_set_name_url  #88 (line in Coconut source)
                file = _coconut_match_set_name_file  #88 (line in Coconut source)
                path = _coconut_match_set_name_path  #88 (line in Coconut source)
                hash_ = _coconut_match_set_name_hash_  #88 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #88 (line in Coconut source)
                if not file.endswith(".dhall"):  #90 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_18[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_18[2], _coconut.str_like_types))):  #88 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addPreludeExtensions:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Embed(Import(url._replace(path=(*path, file + ".dhall")), hash_, mode)))  #92 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut_match_check_3 = False  #88 (line in Coconut source)

        if not _coconut_match_check_3:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_3 = True  #93 (line in Coconut source)
            if _coconut_match_check_3:  #93 (line in Coconut source)

                return nothing  #93 (line in Coconut source)



        if _coconut_match_check_3 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def addPreludeExtensions:', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




if TYPE_CHECKING:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def useToMap(e: Expr) -> Maybe[Expr]:  #96 (line in Coconut source)
        """
    useToMap :: Expr s a -> Maybe (Expr s a)
    -- a list of records of a mapKey and a mapValue as what toMap gives
    """  #96 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        if _coconut.isinstance(e, ListLit) and _coconut.bool():  #102 (line in Coconut source)
            _coconut_case_item_9 = _coconut.fields_of(ListLit)(e)[1]  #102 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #102 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 0  #102 (line in Coconut source)
            tp = _coconut.fields_of(ListLit)(e)[0]  #102 (line in Coconut source)
            return Just(ToMap(RecordLit({}), tp)) if tp is not None and _is_map(tp) else nothing  #102 (line in Coconut source)
        if _coconut.isinstance(e, ListLit):  #103 (line in Coconut source)
            items = _coconut.fields_of(ListLit)(e)[1]  #103 (line in Coconut source)
            _coconut_where_entries_0 = [_entry(shallowDenote(item)) for item in items]  #105 (line in Coconut source)
            return nothing if None in _coconut_where_entries_0 else Just(ToMap(RecordLit(dict(_coconut_where_entries_0)), None))  # type: ignore  #104 (line in Coconut source)

        return nothing  #106 (line in Coconut source)


else:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": 'Maybe[Expr]'})  #100 (line in Coconut source)
    def useToMap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)
        """
    useToMap :: Expr s a -> Maybe (Expr s a)
    -- a list of records of a mapKey and a mapValue as what toMap gives
    """  #96 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        if not _coconut_match_check_4:  #102 (line in Coconut source)
            if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, ListLit):  #102 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_22[0]  #102 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22[1]  #102 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 0):  #102 (line in Coconut source)
                            if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                _coconut_match_check_4 = True  #102 (line in Coconut source)
            if _coconut_match_check_4:  #102 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #102 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #102 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def useToMap:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #102 (line in Coconut source)

                if tp is not None and _is_map(tp):  #102 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(ToMap(RecordLit({}), tp))  #102 (line in Coconut source)
                return nothing  #102 (line in Coconut source)

        if not _coconut_match_check_4:  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, ListLit):  #103 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_25[1]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_4 = True  #103 (line in Coconut source)
            if _coconut_match_check_4:  #103 (line in Coconut source)
                items = _coconut_match_set_name_items  #103 (line in Coconut source)

                _coconut_where_entries_0 = [_entry(shallowDenote(item)) for item in items]  #105 (line in Coconut source)
                if None in _coconut_where_entries_0:  # type: ignore  #104 (line in Coconut source)
                    return nothing  # type: ignore  #104 (line in Coconut source)
                return _coconut_tail_call_of(Just)(ToMap(RecordLit(dict(_coconut_where_entries_0)), None))  # type: ignore  #104 (line in Coconut source)


        if not _coconut_match_check_4:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_4 = True  #106 (line in Coconut source)
            if _coconut_match_check_4:  #106 (line in Coconut source)

                return nothing  #106 (line in Coconut source)



        if _coconut_match_check_4 is False:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def useToMap:', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)




@_coconut_tco  #109 (line in Coconut source)
def _is_map(tp: Expr) -> bool:  #109 (line in Coconut source)
    _coconut_case_match_to_1 = shallowDenote(tp)  #110 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #111 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        _coconut_match_set_name_f = _coconut_sentinel  #111 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #111 (line in Coconut source)
        f = _coconut_sentinel  #111 (line in Coconut source)
        x = _coconut_sentinel  #111 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, App):  #111 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_1, App, 'App', 2)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #111 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_match_temp_26[0]  #111 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_26[1]  #111 (line in Coconut source)
            _coconut_case_match_check_1 = True  #111 (line in Coconut source)
    if _coconut_case_match_check_1:  #111 (line in Coconut source)
        f = _coconut_match_set_name_f  #111 (line in Coconut source)
        x = _coconut_match_set_name_x  #111 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #111 (line in Coconut source)
        if TYPE_CHECKING:  #111 (line in Coconut source)
            return shallowDenote(f) == Builtin("List") and _is_entry(shallowDenote(x))  #111 (line in Coconut source)
        else:  #111 (line in Coconut source)
            _coconut_tail_operand_0 = shallowDenote(f) == Builtin("List")  #111 (line in Coconut source)
            if not _coconut_tail_operand_0:  #111 (line in Coconut source)
                return _coconut_tail_operand_0  #111 (line in Coconut source)
            return _coconut_tail_call_of(_is_entry)(shallowDenote(x))  #111 (line in Coconut source)

    return False  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_map)  #109 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    def _is_entry(tp: Expr) -> bool:  #115 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, Record, 'Record', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        if _coconut.isinstance(tp, Record) and _coconut.bool():  #117 (line in Coconut source)
            rest = key = _coconut_sentinel  #117 (line in Coconut source)
            _coconut_case_item_10 = _coconut.fields_of(Record)(tp)[0]  #117 (line in Coconut source)
            return not rest and shallowDenote(key) == Builtin("Text")  #117 (line in Coconut source)
        return False  #118 (line in Coconut source)


else:  #115 (line in Coconut source)
    @_coconut_match_params('1 tp', {"tp": 'Expr', "return": 'bool'})  #115 (line in Coconut source)
    def _is_entry(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        if not _coconut_match_check_5:  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Record):  #117 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Record, 'Record', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #117 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28[0]  #117 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_29, _coconut.dict) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Mapping)):  #117 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29.get("mapKey", _coconut_sentinel)  #117 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_temp_29.get("mapValue", _coconut_sentinel)  #117 (line in Coconut source)
                            if (_coconut_match_temp_30 is not _coconut_sentinel) and (_coconut_match_temp_31 is not _coconut_sentinel):  #117 (line in Coconut source)
                                _coconut_match_set_name_key = _coconut_match_temp_30  #117 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut.dict((k, v) for items, keys in ((_coconut_match_temp_29.items(), _coconut.set(("mapKey", "mapValue"))),) for k, v in items if k not in keys)  #117 (line in Coconut source)
                                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                                    _coconut_match_check_5 = True  #117 (line in Coconut source)
            if _coconut_match_check_5:  #117 (line in Coconut source)
                key = _coconut_match_set_name_key  #117 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #117 (line in Coconut source)

                return not rest and shallowDenote(key) == Builtin("Text")  #117 (line in Coconut source)

        if not _coconut_match_check_5:  #118 (line in Coconut source)
            if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_5 = True  #118 (line in Coconut source)
            if _coconut_match_check_5:  #118 (line in Coconut source)

                return False  #118 (line in Coconut source)



        if _coconut_match_check_5 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_entry:', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)




if TYPE_CHECKING:  #121 (line in Coconut source)
    def _entry(e: Expr) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, Expr])]:  #121 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        if _coconut.isinstance(e, RecordLit) and _coconut.bool():  #123 (line in Coconut source)
            rest = key = value = _coconut_sentinel  #123 (line in Coconut source)
            _coconut_case_item_11 = _coconut.fields_of(RecordLit)(e)[0]  #123 (line in Coconut source)
            if not rest:  #123 (line in Coconut source)
                _coconut_case_match_to_2 = shallowDenote(key)  #124 (line in Coconut source)
                _coconut_case_match_check_2 = False  # type: _coconut.bool  #125 (line in Coconut source)
                if TYPE_CHECKING:  #125 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #125 (line in Coconut source)
                    name = _coconut_sentinel  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, TextLit):  #125 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_2, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #125 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_32[0]  #125 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_32[1]  #125 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 0):  #125 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #125 (line in Coconut source)
                if _coconut_case_match_check_2:  #125 (line in Coconut source)
                    name = _coconut_match_set_name_name  #125 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #125 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case TextLit((), name) = (name, value)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #125 (line in Coconut source)
                    return (name, value)  #125 (line in Coconut source)
                return None  #126 (line in Coconut source)
        return None  #127 (line in Coconut source)


else:  #121 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[str, Expr])]'})  #121 (line in Coconut source)
    def _entry(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        if not _coconut_match_check_6:  #123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, RecordLit):  #123 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #123 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35[0]  #123 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_36, _coconut.dict) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Mapping)):  #123 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_temp_36.get("mapKey", _coconut_sentinel)  #123 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_36.get("mapValue", _coconut_sentinel)  #123 (line in Coconut source)
                            if (_coconut_match_temp_37 is not _coconut_sentinel) and (_coconut_match_temp_38 is not _coconut_sentinel):  #123 (line in Coconut source)
                                _coconut_match_set_name_key = _coconut_match_temp_37  #123 (line in Coconut source)
                                _coconut_match_set_name_value = _coconut_match_temp_38  #123 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut.dict((k, v) for items, keys in ((_coconut_match_temp_36.items(), _coconut.set(("mapKey", "mapValue"))),) for k, v in items if k not in keys)  #123 (line in Coconut source)
                                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                                    _coconut_match_check_6 = True  #123 (line in Coconut source)
            if _coconut_match_check_6:  #123 (line in Coconut source)
                key = _coconut_match_set_name_key  #123 (line in Coconut source)
                value = _coconut_match_set_name_value  #123 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #123 (line in Coconut source)
                if not rest:  #123 (line in Coconut source)

                    _coconut_case_match_to_2 = shallowDenote(key)  #124 (line in Coconut source)
                    _coconut_case_match_check_2 = False  # type: _coconut.bool  #125 (line in Coconut source)
                    if TYPE_CHECKING:  #125 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_sentinel  #125 (line in Coconut source)
                        name = _coconut_sentinel  #125 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, TextLit):  #125 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_2, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #125 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_temp_32[0]  #125 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_32[1]  #125 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 0):  #125 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #125 (line in Coconut source)
                    if _coconut_case_match_check_2:  #125 (line in Coconut source)
                        name = _coconut_match_set_name_name  #125 (line in Coconut source)
                    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #125 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case TextLit((), name) = (name, value)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)
                    if _coconut_case_match_check_2 is True:  #125 (line in Coconut source)
                        return (name, value)  #125 (line in Coconut source)
                    return None  #126 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_6 = False  #123 (line in Coconut source)

        if not _coconut_match_check_6:  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_6 = True  #127 (line in Coconut source)
            if _coconut_match_check_6:  #127 (line in Coconut source)

                return None  #127 (line in Coconut source)



        if _coconut_match_check_6 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _entry:', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




__all__ = [  #130 (line in Coconut source)
    "lint",  #131 (line in Coconut source)
    "rewritten",  #132 (line in Coconut source)
    "removeUnusedBindings",  #133 (line in Coconut source)
    "isOrContainsAssert",  #134 (line in Coconut source)
    "fixAssert",  #135 (line in Coconut source)
    "fixParentPath",  #136 (line in Coconut source)
    "addPreludeExtensions",  #137 (line in Coconut source)
    "useToMap"]  #138 (line in Coconut source)
