#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe612ac17

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Text/Earley/Grammar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Earley.Grammar: context-free grammars, made of productions (Prod), which
are Applicative and Alternative.

What a production is made of can be recursive, on the left too, if it's a
nonterminal. In Haskell those are made with mdo and rule; here, a function
that's a nonterminal can use any other, and itself:

    @nonterminal
    def total() -> Prod[int] =
        ((x, y) => x + y)$ <$> total <* token("+") <*> number <|> number

    fullParses(parser(total), "1+2+3")
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.classes import asTypeOf  #18 (line in Coconut source)
from prelude.base.classes import mappend  #18 (line in Coconut source)
from prelude.base.classes import mempty  #18 (line in Coconut source)
from prelude.base.do_notation import Monadic  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #60 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Prod: 'Prod[_coconut.typing.Any]'  #25 (line in Coconut source)
class _coconut_union_Prod(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
    """
    data Prod r e t a
    -- something to parse a list of tokens as, with a result of type a. (r, e,
    --  and t aren't in the type here: t is the type of the tokens, and e of
    --  the names of things that were expected)
    """  #31 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Prod[_coconut.typing.Any]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Prod[_coconut.typing.Any]]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('Terminal', 'NonTerminal', '_Pure', '_Map', '_Ap', 'Alts', 'Named')  #25 (line in Coconut source)

    @staticmethod  #41 (line in Coconut source)
    def __pure__(x: T.Any) -> Prod:  #42 (line in Coconut source)
        return _Pure(x)  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def __empty__() -> Prod:  #45 (line in Coconut source)
        return Alts(())  #45 (line in Coconut source)


    if TYPE_CHECKING:  #47 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Prod[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #47 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #47 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #47 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #47 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #47 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #47 (line in Coconut source)
            if not _coconut_match_check_0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
                if TYPE_CHECKING:  #49 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #49 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #49 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #49 (line in Coconut source)
                    p = _coconut_sentinel  #49 (line in Coconut source)
                    name = _coconut_sentinel  #49 (line in Coconut source)
                    func = _coconut_sentinel  #49 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #49 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Named):  #49 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Named and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, Named, 'Named', 2)  #49 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #49 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #49 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_2[0]  #49 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_2[1]  #49 (line in Coconut source)
                            if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                _coconut_match_check_0 = True  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    p = _coconut_match_set_name_p  #49 (line in Coconut source)
                    name = _coconut_match_set_name_name  #49 (line in Coconut source)
                    func = _coconut_match_set_name_func  #49 (line in Coconut source)

                    return Named(p.__fmap__(func), name)  #49 (line in Coconut source)

            if not _coconut_match_check_0:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #50 (line in Coconut source)
                    p = _coconut_sentinel  #50 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #50 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Alts):  #50 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Alts and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Alts, 'Alts', 1)  #50 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #50 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #50 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 0):  #50 (line in Coconut source)
                                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                    _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    p = _coconut_match_set_name_p  #50 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #50 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def __fmap__[B]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)

                    return p  #50 (line in Coconut source)

            if not _coconut_match_check_0:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
                if TYPE_CHECKING:  #51 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #51 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #51 (line in Coconut source)
                    p = _coconut_sentinel  #51 (line in Coconut source)
                    func = _coconut_sentinel  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #51 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #51 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_6  #51 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_7  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    p = _coconut_match_set_name_p  #51 (line in Coconut source)
                    func = _coconut_match_set_name_func  #51 (line in Coconut source)

                    return _Map(func, p)  #51 (line in Coconut source)


            if _coconut_match_check_0 is False:  #47 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)




    if TYPE_CHECKING:  #53 (line in Coconut source)
        @_coconut_tco  #53 (line in Coconut source)
        def __ap__(self: _coconut.typing.Union[Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]], other: T.Any) -> Prod:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        @_coconut_tco  #53 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'T.Any', "return": 'Prod'}, classdict=_coconut.locals())  #54 (line in Coconut source)
        def __ap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #53 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #53 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #53 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
            if not _coconut_match_check_1:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
                if TYPE_CHECKING:  #55 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #55 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #55 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #55 (line in Coconut source)
                    p = _coconut_sentinel  #55 (line in Coconut source)
                    name = _coconut_sentinel  #55 (line in Coconut source)
                    q = _coconut_sentinel  #55 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #55 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #55 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Named):  #55 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Named and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Named, 'Named', 2)  #55 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_9  #55 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #55 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_10[0]  #55 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_10[1]  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_1 = True  #55 (line in Coconut source)
                if _coconut_match_check_1:  #55 (line in Coconut source)
                    p = _coconut_match_set_name_p  #55 (line in Coconut source)
                    name = _coconut_match_set_name_name  #55 (line in Coconut source)
                    q = _coconut_match_set_name_q  #55 (line in Coconut source)

                    return Named(p.__ap__(q), name)  #55 (line in Coconut source)

            if not _coconut_match_check_1:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
                if TYPE_CHECKING:  #56 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #56 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #56 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #56 (line in Coconut source)
                    func = _coconut_sentinel  #56 (line in Coconut source)
                    q = _coconut_sentinel  #56 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #56 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #56 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, _Pure):  #56 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Pure and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, _Pure, '_Pure', 1)  #56 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_12  #56 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #56 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_13[0]  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_1 = True  #56 (line in Coconut source)
                if _coconut_match_check_1:  #56 (line in Coconut source)
                    func = _coconut_match_set_name_func  #56 (line in Coconut source)
                    q = _coconut_match_set_name_q  #56 (line in Coconut source)

                    return _coconut_tail_call_of(asProd(q).__fmap__)(func)  #56 (line in Coconut source)

            if not _coconut_match_check_1:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #57 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #57 (line in Coconut source)
                    p = _coconut_sentinel  #57 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #57 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #57 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Alts):  #57 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Alts and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Alts, 'Alts', 1)  #57 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #57 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15[0]  #57 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 0):  #57 (line in Coconut source)
                                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                    _coconut_match_check_1 = True  #57 (line in Coconut source)
                if _coconut_match_check_1:  #57 (line in Coconut source)
                    p = _coconut_match_set_name_p  #57 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #57 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def __ap__:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)

                    return p  #57 (line in Coconut source)

            if not _coconut_match_check_1:  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
                if TYPE_CHECKING:  #58 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #58 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #58 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #58 (line in Coconut source)
                    p = _coconut_sentinel  #58 (line in Coconut source)
                    q = _coconut_sentinel  #58 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #58 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #58 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_17  #58 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_18  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_1 = True  #58 (line in Coconut source)
                if _coconut_match_check_1:  #58 (line in Coconut source)
                    p = _coconut_match_set_name_p  #58 (line in Coconut source)
                    q = _coconut_match_set_name_q  #58 (line in Coconut source)

                    return _Ap(p, asProd(q))  #58 (line in Coconut source)


            if _coconut_match_check_1 is False:  #53 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __ap__:', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)




    if TYPE_CHECKING:  #60 (line in Coconut source)
        @_coconut_tco  #60 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]], other: Prod[_coconut_typevar_B_1]) -> Prod[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_1]]:  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #60 (line in Coconut source)
    else:  #60 (line in Coconut source)
        @_coconut_tco  #60 (line in Coconut source)
        @_coconut_match_params('2 self, other')  #61 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #60 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #60 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #60 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #60 (line in Coconut source)
            if not _coconut_match_check_2:  #62 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
                if TYPE_CHECKING:  #62 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #62 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #62 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #62 (line in Coconut source)
                    p = _coconut_sentinel  #62 (line in Coconut source)
                    name = _coconut_sentinel  #62 (line in Coconut source)
                    q = _coconut_sentinel  #62 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #62 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #62 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Named):  #62 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Named and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, Named, 'Named', 2)  #62 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_20  #62 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #62 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_21[0]  #62 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_21[1]  #62 (line in Coconut source)
                            if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                _coconut_match_check_2 = True  #62 (line in Coconut source)
                if _coconut_match_check_2:  #62 (line in Coconut source)
                    p = _coconut_match_set_name_p  #62 (line in Coconut source)
                    name = _coconut_match_set_name_name  #62 (line in Coconut source)
                    q = _coconut_match_set_name_q  #62 (line in Coconut source)

                    return Named(p.__alt__(q), name)  #62 (line in Coconut source)

            if not _coconut_match_check_2:  #63 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
                if TYPE_CHECKING:  #63 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #63 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #63 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #63 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #63 (line in Coconut source)
                    p = _coconut_sentinel  #63 (line in Coconut source)
                    q = _coconut_sentinel  #63 (line in Coconut source)
                    name = _coconut_sentinel  #63 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #63 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[0]  #63 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #63 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Named):  #63 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Named and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, Named, 'Named', 2)  #63 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #63 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_23[0]  #63 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_23[1]  #63 (line in Coconut source)
                            if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                _coconut_match_check_2 = True  #63 (line in Coconut source)
                if _coconut_match_check_2:  #63 (line in Coconut source)
                    p = _coconut_match_set_name_p  #63 (line in Coconut source)
                    q = _coconut_match_set_name_q  #63 (line in Coconut source)
                    name = _coconut_match_set_name_name  #63 (line in Coconut source)

                    return Named(p.__alt__(q), name)  #63 (line in Coconut source)

            if not _coconut_match_check_2:  #64 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
                if TYPE_CHECKING:  #64 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #64 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #64 (line in Coconut source)
                    p = _coconut_sentinel  #64 (line in Coconut source)
                    q = _coconut_sentinel  #64 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #64 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #64 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_24  #64 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_25  #64 (line in Coconut source)
                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                        _coconut_match_check_2 = True  #64 (line in Coconut source)
                if _coconut_match_check_2:  #64 (line in Coconut source)
                    p = _coconut_match_set_name_p  #64 (line in Coconut source)
                    q = _coconut_match_set_name_q  #64 (line in Coconut source)

                    return _coconut_tail_call_of(alts)([p, asProd(q)])  #64 (line in Coconut source)


            if _coconut_match_check_2 is False:  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__[B]:', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




    @_coconut_tco  #66 (line in Coconut source)
    def __many__(self: _coconut.typing.Union[Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]]) -> Prod[T.List[_coconut_typevar_A_0]]:  # pyright: ignore[reportGeneralTypeIssues]  #66 (line in Coconut source)
        _coconut_where_repeated_0 = nonterminal(lambda: alts([_Pure(None), _Ap(_Map(_and_then, _coconut_where_repeated_0), self)]))  #68 (line in Coconut source)

        return _coconut_tail_call_of(_coconut_where_repeated_0.__fmap__)(_in_order)  #67 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]]) -> Prod[T.List[_coconut_typevar_A_0]]:  # pyright: ignore[reportGeneralTypeIssues]  #70 (line in Coconut source)
        _coconut_where_repeated_1 = nonterminal(  #72 (line in Coconut source)
            lambda: alts([self.__fmap__(_and_then(None)), _Ap(_Map(_and_then, _coconut_where_repeated_1), self)]))  #73 (line in Coconut source)

        return _coconut_tail_call_of(_coconut_where_repeated_1.__fmap__)(_in_order)  #71 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]], other: T.Any) -> Prod:  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__(lambda x: _coconut_partial(mappend, x)).__ap__)(other)  #76 (line in Coconut source)


    @staticmethod  #78 (line in Coconut source)
    def __mempty__() -> Prod:  #79 (line in Coconut source)
        return _Pure(mempty)  #79 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)
        return "<Prod>"  #81 (line in Coconut source)


# (What's repeated is on the left of the rule for it, since that's what takes
#  the least time to parse, so its results are pairs of what came before and
#  the last one.)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Prod'))(_coconut_union_Prod)  #25 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_fields_Terminal(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], Maybe[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __match_args__ = ('test',)  #32 (line in Coconut source)
        def __new__(cls, test: '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]') -> 'Terminal[_coconut.typing.Any]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def test(self) -> '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_Terminal(_coconut.typing.NamedTuple("Terminal", [("test", '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class Terminal(_coconut_union_Prod[_coconut_typevar_A_0], _coconut_data_fields_Terminal[_coconut_typevar_A_0], _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('test',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (test,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('test',))  #32 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_NonTerminal(_coconut.typing.Tuple['_coconut.typing.Callable[[], Prod]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __match_args__ = ('production',)  #33 (line in Coconut source)
        def __new__(cls, production: '_coconut.typing.Callable[[], Prod]') -> 'NonTerminal[_coconut.typing.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def production(self) -> '_coconut.typing.Callable[[], Prod]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_NonTerminal(_coconut.typing.NamedTuple("NonTerminal", [("production", '_coconut.typing.Callable[[], Prod]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class NonTerminal(_coconut_union_Prod[_coconut_typevar_A_0], _coconut_data_fields_NonTerminal[_coconut_typevar_A_0], _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('production',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        production: _coconut.typing.Callable[[], Prod]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (production,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('production',))  #33 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __match_args__ = ('value',)  #34 (line in Coconut source)
        def __new__(cls, value: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def value(self) -> 'T.Any':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.NamedTuple("_Pure", [("value", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class _Pure(_coconut_union_Prod[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('value',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        value: T.Any  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #34 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], T.Any]', 'Prod'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __match_args__ = ('func', 'mapped')  #35 (line in Coconut source)
        def __new__(cls, func: '_coconut.typing.Callable[[T.Any], T.Any]', mapped: 'Prod') -> '_Map[_coconut.typing.Any]':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def mapped(self) -> 'Prod':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.typing.NamedTuple("_Map", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("mapped", 'Prod')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __slots__ = ()  #35 (line in Coconut source)
class _Map(_coconut_union_Prod[_coconut_typevar_A_0], _coconut_data_fields__Map[_coconut_typevar_A_0], _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('func', 'mapped')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #35 (line in Coconut source)
        mapped: Prod  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, mapped,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'mapped'))  #35 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut.typing.Tuple['Prod', 'Prod'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('funcs', 'args')  #36 (line in Coconut source)
        def __new__(cls, funcs: 'Prod', args: 'Prod') -> '_Ap[_coconut.typing.Any]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def funcs(self) -> 'Prod':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def args(self) -> 'Prod':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut.typing.NamedTuple("_Ap", [("funcs", 'Prod'), ("args", 'Prod')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class _Ap(_coconut_union_Prod[_coconut_typevar_A_0], _coconut_data_fields__Ap[_coconut_typevar_A_0], _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('funcs', 'args')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        funcs: Prod  #36 (line in Coconut source)
        args: Prod  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (funcs, args,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('funcs', 'args'))  #36 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_Alts(_coconut.typing.Tuple['T.Tuple[Prod, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __match_args__ = ('options',)  #37 (line in Coconut source)
        def __new__(cls, options: 'T.Tuple[Prod, ...]') -> 'Alts[_coconut.typing.Any]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def options(self) -> 'T.Tuple[Prod, ...]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_Alts(_coconut.typing.NamedTuple("Alts", [("options", 'T.Tuple[Prod, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class Alts(_coconut_union_Prod[_coconut_typevar_A_0], _coconut_data_fields_Alts[_coconut_typevar_A_0], _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('options',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        options: T.Tuple[Prod, ...]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options',))  #37 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_fields_Named(_coconut.typing.Tuple['Prod', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        __match_args__ = ('prod', 'name')  #38 (line in Coconut source)
        def __new__(cls, prod: 'Prod', name: 'T.Any') -> 'Named[_coconut.typing.Any]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def prod(self) -> 'Prod':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def name(self) -> 'T.Any':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    class _coconut_data_fields_Named(_coconut.typing.NamedTuple("Named", [("prod", 'Prod'), ("name", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        __slots__ = ()  #38 (line in Coconut source)
class Named(_coconut_union_Prod[_coconut_typevar_A_0], _coconut_data_fields_Named[_coconut_typevar_A_0], _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('prod', 'name')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        prod: Prod  #38 (line in Coconut source)
        name: T.Any  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prod, name,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prod', 'name'))  #38 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    Prod = _coconut.typing.Union[Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]]  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_Prod.__union_variants__ = (Terminal, NonTerminal, _Pure, _Map, _Ap, Alts, Named)  #25 (line in Coconut source)
    _coconut_union_Prod.__union__ = _coconut_union_Prod  #25 (line in Coconut source)
    Prod = _coconut_union_Prod  #25 (line in Coconut source)

def _and_then(before: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #89 (line in Coconut source)
    return lambda x: (before, x)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_then)  #89 (line in Coconut source)


def _in_order(pairs: T.Any) -> T.List[T.Any]:  #92 (line in Coconut source)
    return [*unfold(lambda rest: None if rest is None else (rest[1], rest[0]), pairs),][::-1]  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #92 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def asProd(p: T.Any) -> Prod:  #96 (line in Coconut source)
    """
    -- resolves placeholders like pure(x) and empty to a Prod (this isn't in
    --  Haskell's)
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _nothing_at_all)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asProd)  #96 (line in Coconut source)


_nothing_at_all: Prod = Alts(())  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #107 (line in Coconut source)

def terminal(test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_1]]) -> Prod[_coconut_typevar_A_1]:  #107 (line in Coconut source)
    """
    terminal :: (t -> Maybe a) -> Prod r e t a
    -- a token that test has Just a result for
    """  #111 (line in Coconut source)
    return Terminal(test)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(terminal)  #107 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #115 (line in Coconut source)

def named(p: Prod[_coconut_typevar_A_2], name: T.Any) -> Prod[_coconut_typevar_A_2]:  #115 (line in Coconut source)
    """
    (<?>) :: Prod r e t a -> e -> Prod r e t a
    named = (<?>)
    -- p, which a Report says was expected as this name
    """  #120 (line in Coconut source)
    return Named(asProd(p), name)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(named)  #115 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: T.Any, name: T.Any) -> Prod:  #124 (line in Coconut source)
    return _coconut_tail_call_of(named)(p, name)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #124 (line in Coconut source)


def alts(options: _coconut.typing.Iterable[Prod]) -> Prod:  #127 (line in Coconut source)
    """
    -- any of these. (Haskell's takes what to do with the results too)
    """  #130 (line in Coconut source)
    _coconut_case_match_to_0 = [one for p in options for one in _options(p)]  #131 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #132 (line in Coconut source)
    if TYPE_CHECKING:  #132 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #132 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_sentinel  #132 (line in Coconut source)
        p = _coconut_sentinel  #132 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #132 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_case_match_to_0[0]  #132 (line in Coconut source)
        _coconut_case_match_check_0 = True  #132 (line in Coconut source)
    if _coconut_case_match_check_0:  #132 (line in Coconut source)
        p = _coconut_match_set_name_p  #132 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #132 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [p] = p\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #132 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
        return p  #132 (line in Coconut source)
    if TYPE_CHECKING:  #133 (line in Coconut source)
        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #133 (line in Coconut source)
    ps = _coconut_case_match_to_0  #133 (line in Coconut source)
    return Alts(tuple(ps))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alts)  #127 (line in Coconut source)


if TYPE_CHECKING:  #136 (line in Coconut source)
    def _options(p: Prod) -> _coconut.typing.Iterable[Prod]:  #136 (line in Coconut source)
        """The alternatives that a production is made of."""  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'Prod', "return": '_coconut.typing.Iterable[Prod]'})  #136 (line in Coconut source)
    def _options(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """The alternatives that a production is made of."""  #136 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

        if TYPE_CHECKING:  #136 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #136 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        if not _coconut_match_check_3:  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_sentinel  #139 (line in Coconut source)
                options = _coconut_sentinel  #139 (line in Coconut source)
            if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Alts):  #139 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Alts and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, Alts, 'Alts', 1)  #139 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_27[0]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_3 = True  #139 (line in Coconut source)
            if _coconut_match_check_3:  #139 (line in Coconut source)
                options = _coconut_match_set_name_options  #139 (line in Coconut source)

                return options  #139 (line in Coconut source)

        if not _coconut_match_check_3:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #140 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_sentinel  #140 (line in Coconut source)
                func = _coconut_sentinel  #140 (line in Coconut source)
                options = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _Map):  #140 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _Map and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, _Map, '_Map', 2)  #140 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_29[0]  #140 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29[1]  #140 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_30, Alts):  #140 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Alts and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, Alts, 'Alts', 1)  #140 (line in Coconut source)
                            if _coconut_match_temp_31 is not None:  #140 (line in Coconut source)
                                _coconut_match_set_name_options = _coconut_match_temp_31[0]  #140 (line in Coconut source)
                                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                    _coconut_match_check_3 = True  #140 (line in Coconut source)
            if _coconut_match_check_3:  #140 (line in Coconut source)
                func = _coconut_match_set_name_func  #140 (line in Coconut source)
                options = _coconut_match_set_name_options  #140 (line in Coconut source)

                return [p.__fmap__(func) for p in options]  #140 (line in Coconut source)

        if not _coconut_match_check_3:  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #141 (line in Coconut source)
                p = _coconut_sentinel  #141 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #141 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_32  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_3 = True  #141 (line in Coconut source)
            if _coconut_match_check_3:  #141 (line in Coconut source)
                p = _coconut_match_set_name_p  #141 (line in Coconut source)

                return [p,]  #141 (line in Coconut source)



        if _coconut_match_check_3 is False:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _options:', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #144 (line in Coconut source)

def nonterminal(production: _coconut.typing.Callable[[], Prod[_coconut_typevar_A_3]]) -> Prod[_coconut_typevar_A_3]:  #144 (line in Coconut source)
    """
    nonterminal(production) is a Prod whose production can use it, or others
    that aren't defined yet, since production is only called when the grammar
    is used. (It's a decorator, and isn't in Haskell, where that takes mdo.)
    """  #149 (line in Coconut source)
    found: T.List[Prod] = []  #150 (line in Coconut source)

    def once() -> Prod:  #152 (line in Coconut source)
        if not found:  #153 (line in Coconut source)
            found.append(asProd(production()))  #154 (line in Coconut source)
        return found[0]  #155 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(once, None, lambda: {"Prod": lambda: Prod})  #152 (line in Coconut source)


    return NonTerminal(once)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonterminal)  #144 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #160 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #170 (line in Coconut source)
if TYPE_CHECKING:  #160 (line in Coconut source)
    class _coconut_data_fields_Grammar(_coconut.typing.Tuple['_coconut_typevar_A_4'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #160 (line in Coconut source)
        __match_args__ = ('result',)  #160 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_A_4'):  #160 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #160 (line in Coconut source)
        @_coconut.property  #160 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_4':  #160 (line in Coconut source)
            raise _coconut.NotImplementedError()  #160 (line in Coconut source)
else:  #160 (line in Coconut source)
    class _coconut_data_fields_Grammar(_coconut.typing.NamedTuple("Grammar", [("result", '_coconut_typevar_A_4')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #160 (line in Coconut source)
        __slots__ = ()  #160 (line in Coconut source)
class Grammar(_coconut_data_fields_Grammar[_coconut_typevar_A_4], Monadic[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #160 (line in Coconut source)
    """
    data Grammar r a
    -- something, usually a Prod, that's made with rules
    """  #164 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('result',)  #160 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        result: _coconut_typevar_A_4  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)

    @staticmethod  #165 (line in Coconut source)
    def __pure__(x: T.Any) -> Grammar:  #166 (line in Coconut source)
        return Grammar(x)  #166 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2]) -> Grammar[_coconut_typevar_B_2]:  #168 (line in Coconut source)
        return Grammar(func(self.result))  #168 (line in Coconut source)


    @_coconut_tco  #170 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_4], Grammar[_coconut_typevar_B_3]]) -> Grammar[_coconut_typevar_B_3]:  #170 (line in Coconut source)
        return _coconut_tail_call_of(T.cast)(Grammar, (asTypeOf)(func(self.result), self))  #170 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #170 (line in Coconut source)

def rule(p: _coconut.typing.Union[Prod, (_coconut.typing.Callable[[], Prod])]) -> Grammar[Prod]:  #173 (line in Coconut source)
    """
    rule :: Prod r e t a -> Grammar r (Prod r e t a)
    -- a new nonterminal. For one that's in its own production, with mfix, p
    --  is a function: mfix(xs => rule(() => pure(None) <|> xs() <* token("x")))
    """  #178 (line in Coconut source)
    return Grammar(nonterminal(p if (callable)(p) else lambda: p))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rule)  #173 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #182 (line in Coconut source)

def runGrammar(grammar: _coconut.typing.Union[Grammar[Prod[_coconut_typevar_A_5]], Prod[_coconut_typevar_A_5]]) -> Prod[_coconut_typevar_A_5]:  #182 (line in Coconut source)
    """
    -- the Prod that a grammar makes (a Prod is one already)
    """  #185 (line in Coconut source)
    return grammar.result if (isinstance)(grammar, Grammar) else grammar  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGrammar)  #182 (line in Coconut source)


__all__ = [  #189 (line in Coconut source)
    "nonterminal",  #190 (line in Coconut source)
    "Prod",  #191 (line in Coconut source)
    "asProd",  #192 (line in Coconut source)
    "terminal",  #193 (line in Coconut source)
    "named",  #194 (line in Coconut source)
    "alts",  #195 (line in Coconut source)
    "Grammar",  #196 (line in Coconut source)
    "rule",  #197 (line in Coconut source)
    "runGrammar", "_coconut_op_U3c_U3f_U3e",  #198 (line in Coconut source)
    "Terminal",  #200 (line in Coconut source)
    "NonTerminal",  #201 (line in Coconut source)
    "Alts",  #202 (line in Coconut source)
    "Named"]  #203 (line in Coconut source)
