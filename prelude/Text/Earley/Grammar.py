#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3737cea8

# Compiled with Coconut version 3.4.0-post_dev141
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.classes import asTypeOf  #18 (line in Coconut source)
from prelude.base.classes import mappend  #18 (line in Coconut source)
from prelude.base.classes import mempty  #18 (line in Coconut source)
from prelude.base.do_notation import Monadic  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #60 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_type_first_Prod(_coconut.type_first['Prod']): pass  # pyright: ignore[reportMissingTypeArgument]  #25 (line in Coconut source)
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

            if _coconut.isinstance(self, Named):  #49 (line in Coconut source)
                _coconut_case_p_0 = self.prod  #49 (line in Coconut source)
                name = self.name  #49 (line in Coconut source)
                return Named(_coconut_case_p_0.__fmap__(func), name)  #49 (line in Coconut source)
            if _coconut.isinstance(self, Alts) and _coconut.isinstance(self.options, _coconut.abc.Sequence) and not _coconut.isinstance(self.options, (_coconut.str, _coconut.bytes)) and _coconut.len(self.options) == 0 and _coconut.bool():  # type: ignore  #50 (line in Coconut source)
                _coconut_case_p_1 = self  # type: ignore  #50 (line in Coconut source)
                return _coconut_case_p_1  # type: ignore  #50 (line in Coconut source)
            _coconut_case_p_2 = self  #51 (line in Coconut source)
            return _Map(func, _coconut_case_p_2)  #51 (line in Coconut source)

    else:  #47 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #47 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #47 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #47 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #47 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #47 (line in Coconut source)
            if not _coconut_match_check_0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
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

            if not _coconut_match_check_0:  # type: ignore  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #50 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  # type: ignore  #50 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[0]  # type: ignore  #50 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  # type: ignore  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Alts):  # type: ignore  #50 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Alts and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Alts, 'Alts', 1)  # type: ignore  #50 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  # type: ignore  #50 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4[0]  # type: ignore  #50 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 0):  # type: ignore  #50 (line in Coconut source)
                                if not _coconut_match_kwargs:  # type: ignore  #50 (line in Coconut source)
                                    _coconut_match_check_0 = True  # type: ignore  #50 (line in Coconut source)
                if _coconut_match_check_0:  # type: ignore  #50 (line in Coconut source)
                    p = _coconut_match_set_name_p  # type: ignore  #50 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  # type: ignore  #50 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Alts(()) as p, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #50 (line in Coconut source)

                    return p  # type: ignore  #50 (line in Coconut source)

            if not _coconut_match_check_0:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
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
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)




    if TYPE_CHECKING:  #53 (line in Coconut source)
        @_coconut_tco  #53 (line in Coconut source)
        def __ap__(self: _coconut.typing.Union[Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]], other: T.Any) -> Prod:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)

            if _coconut.isinstance(self, Named):  #55 (line in Coconut source)
                _coconut_case_p_3 = self.prod  #55 (line in Coconut source)
                name = self.name  #55 (line in Coconut source)
                _coconut_case_q_0 = other  #55 (line in Coconut source)
                return Named(_coconut_case_p_3.__ap__(_coconut_case_q_0), name)  #55 (line in Coconut source)
            if _coconut.isinstance(self, _Pure):  #56 (line in Coconut source)
                func = self.value  #56 (line in Coconut source)
                _coconut_case_q_1 = other  #56 (line in Coconut source)
                return asProd(_coconut_case_q_1).__fmap__(func)  #56 (line in Coconut source)
            if _coconut.isinstance(self, Alts) and _coconut.isinstance(self.options, _coconut.abc.Sequence) and not _coconut.isinstance(self.options, (_coconut.str, _coconut.bytes)) and _coconut.len(self.options) == 0 and _coconut.bool():  #57 (line in Coconut source)
                _coconut_case_p_4 = self  #57 (line in Coconut source)
                return _coconut_case_p_4  #57 (line in Coconut source)
            _coconut_case_p_5 = self  #58 (line in Coconut source)
            _coconut_case_q_2 = other  #58 (line in Coconut source)
            return _Ap(_coconut_case_p_5, asProd(_coconut_case_q_2))  #58 (line in Coconut source)

    else:  #53 (line in Coconut source)
        @_coconut_tco  #53 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'T.Any', "return": 'Prod'}, classdict=_coconut.locals())  #53 (line in Coconut source)
        def __ap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #53 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #53 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #53 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
            if not _coconut_match_check_1:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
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
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #57 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #57 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Alts):  #57 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Alts and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Alts, 'Alts', 1)  #57 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #57 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15[0]  #57 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 0):  #57 (line in Coconut source)
                                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                    _coconut_match_check_1 = True  #57 (line in Coconut source)
                if _coconut_match_check_1:  #57 (line in Coconut source)
                    p = _coconut_match_set_name_p  #57 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #57 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Alts(()) as p, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)

                    return p  #57 (line in Coconut source)

            if not _coconut_match_check_1:  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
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
                raise _coconut_FunctionMatchError('case def __ap__', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)




    if TYPE_CHECKING:  #60 (line in Coconut source)
        @_coconut_tco  #60 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]], other: Prod[_coconut_typevar_B_1]) -> Prod[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_1]]:  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)

            if _coconut.isinstance(self, Named):  #62 (line in Coconut source)
                _coconut_case_p_6 = self.prod  #62 (line in Coconut source)
                _coconut_case_name_0 = self.name  #62 (line in Coconut source)
                _coconut_case_q_3 = other  #62 (line in Coconut source)
                return Named(_coconut_case_p_6.__alt__(_coconut_case_q_3), _coconut_case_name_0)  #62 (line in Coconut source)
            if _coconut.isinstance(other, Named):  #63 (line in Coconut source)
                _coconut_case_q_4 = other.prod  #63 (line in Coconut source)
                _coconut_case_name_1 = other.name  #63 (line in Coconut source)
                _coconut_case_p_7 = self  #63 (line in Coconut source)
                return Named(_coconut_case_p_7.__alt__(_coconut_case_q_4), _coconut_case_name_1)  #63 (line in Coconut source)
            _coconut_case_p_8 = self  #64 (line in Coconut source)
            _coconut_case_q_5 = other  #64 (line in Coconut source)
            return alts([_coconut_case_p_8, asProd(_coconut_case_q_5)])  #64 (line in Coconut source)

    else:  #60 (line in Coconut source)
        @_coconut_tco  #60 (line in Coconut source)
        @_coconut_match_params('2 self, other')  #60 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #60 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #60 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #60 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #60 (line in Coconut source)
            if not _coconut_match_check_2:  #62 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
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
                raise _coconut_FunctionMatchError('case def __alt__[B]', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




    @_coconut_tco  #66 (line in Coconut source)
    def __many__(self: _coconut.typing.Union[Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]]) -> Prod[T.List[_coconut_typevar_A_0]]:  # pyright: ignore[reportGeneralTypeIssues]  #66 (line in Coconut source)
        _coconut_where_repeated_0 = nonterminal(  #68 (line in Coconut source)
            lambda: alts([_Pure(None), _Ap(_Map(_and_then, _coconut_where_repeated_0), self)]))  #69 (line in Coconut source)

        return _coconut_tail_call_of(_coconut_where_repeated_0.__fmap__)(_in_order)  #67 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]]) -> Prod[T.List[_coconut_typevar_A_0]]:  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
        _coconut_where_repeated_1 = nonterminal(  #74 (line in Coconut source)
            lambda: alts([  #75 (line in Coconut source)
                    self.__fmap__(_and_then(None)),  #77 (line in Coconut source)
                    _Ap(_Map(_and_then, _coconut_where_repeated_1), self)]))  #78 (line in Coconut source)

        return _coconut_tail_call_of(_coconut_where_repeated_1.__fmap__)(_in_order)  #73 (line in Coconut source)


    @_coconut_tco  #83 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]], other: T.Any) -> Prod:  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__(  #83 (line in Coconut source)
            lambda x: _coconut_partial(mappend, x)  #84 (line in Coconut source)
            ).__ap__)(other)  #85 (line in Coconut source)


    @staticmethod  #87 (line in Coconut source)
    def __mempty__() -> Prod:  #88 (line in Coconut source)
        return _Pure(mempty)  #88 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #90 (line in Coconut source)
        return "<Prod>"  #90 (line in Coconut source)


    # (What's repeated is on the left of the rule for it, since that's what takes
    #  the least time to parse, so its results are pairs of what came before and
    #  the last one.)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Prod = _coconut.class_named(_coconut_py_str('Prod'))(_coconut_union_Prod)  #25 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_tuple_Terminal(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], Maybe[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        pass  #32 (line in Coconut source)
    class _coconut_data_fields_Terminal(_coconut_type_first_Prod, _coconut_data_tuple_Terminal[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __match_args__ = ('test',)  #32 (line in Coconut source)
        def __new__(cls, test: '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]') -> 'Terminal[_coconut.typing.Any]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def test(self) -> '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_Terminal(_coconut.NamedTuple("Terminal", [("test", '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (test,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('test',))  #32 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_tuple_NonTerminal(_coconut.typing.Tuple['_coconut.typing.Callable[[], Prod]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        pass  #33 (line in Coconut source)
    class _coconut_data_fields_NonTerminal(_coconut_type_first_Prod, _coconut_data_tuple_NonTerminal[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __match_args__ = ('production',)  #33 (line in Coconut source)
        def __new__(cls, production: '_coconut.typing.Callable[[], Prod]') -> 'NonTerminal[_coconut.typing.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def production(self) -> '_coconut.typing.Callable[[], Prod]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_NonTerminal(_coconut.NamedTuple("NonTerminal", [("production", '_coconut.typing.Callable[[], Prod]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        production: _coconut.typing.Callable[[], Prod]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (production,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('production',))  #33 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_tuple__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        pass  #34 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut_type_first_Prod, _coconut_data_tuple__Pure[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __match_args__ = ('value',)  #34 (line in Coconut source)
        def __new__(cls, value: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def value(self) -> 'T.Any':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.NamedTuple("_Pure", [("value", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        value: T.Any  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #34 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_tuple__Map(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], T.Any]', 'Prod'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        pass  #35 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut_type_first_Prod, _coconut_data_tuple__Map[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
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
    class _coconut_data_fields__Map(_coconut.NamedTuple("_Map", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("mapped", 'Prod')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #35 (line in Coconut source)
        mapped: Prod  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, mapped,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'mapped'))  #35 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_tuple__Ap(_coconut.typing.Tuple[_coconut.typing.Union['Prod', '_coconut_never_type_Prod'], 'Prod'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        pass  #36 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut_type_first_Prod, _coconut_data_tuple__Ap[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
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
    class _coconut_data_fields__Ap(_coconut.NamedTuple("_Ap", [("funcs", 'Prod'), ("args", 'Prod')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        funcs: Prod  #36 (line in Coconut source)
        args: Prod  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (funcs, args,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('funcs', 'args'))  #36 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_tuple_Alts(_coconut.typing.Tuple['T.Tuple[Prod, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        pass  #37 (line in Coconut source)
    class _coconut_data_fields_Alts(_coconut_type_first_Prod, _coconut_data_tuple_Alts[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __match_args__ = ('options',)  #37 (line in Coconut source)
        def __new__(cls, options: 'T.Tuple[Prod, ...]') -> 'Alts[_coconut.typing.Any]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def options(self) -> 'T.Tuple[Prod, ...]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_Alts(_coconut.NamedTuple("Alts", [("options", 'T.Tuple[Prod, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        options: T.Tuple[Prod, ...]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options',))  #37 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_tuple_Named(_coconut.typing.Tuple['Prod', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        pass  #38 (line in Coconut source)
    class _coconut_data_fields_Named(_coconut_type_first_Prod, _coconut_data_tuple_Named[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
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
    class _coconut_data_fields_Named(_coconut.NamedTuple("Named", [("prod", 'Prod'), ("name", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        prod: Prod  #38 (line in Coconut source)
        name: T.Any  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prod, name,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prod', 'name'))  #38 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    _coconut_never_type_Prod: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Terminal[_coconut.typing.Any], _coconut_data_tuple_NonTerminal[_coconut.typing.Any], _coconut_data_tuple__Pure[_coconut.typing.Any], _coconut_data_tuple__Map[_coconut.typing.Any], _coconut_data_tuple__Ap[_coconut.typing.Any], _coconut_data_tuple_Alts[_coconut.typing.Any], _coconut_data_tuple_Named[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #25 (line in Coconut source)
    Prod: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Prod, Terminal[_coconut_typevar_A_0], NonTerminal[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], Alts[_coconut_typevar_A_0], Named[_coconut_typevar_A_0]]  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_Prod.__union_variants__ = (Terminal, NonTerminal, _Pure, _Map, _Ap, Alts, Named)  #25 (line in Coconut source)
    _coconut_union_Prod.__union__ = _coconut_union_Prod  #25 (line in Coconut source)
    Prod = _coconut_union_Prod  #25 (line in Coconut source)

def _and_then(before: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #98 (line in Coconut source)
    return lambda x: (before, x)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_then)  #98 (line in Coconut source)


def _in_order(pairs: T.Any) -> T.List[T.Any]:  #101 (line in Coconut source)
    return [*unfold(lambda rest: None if rest is None else (rest[1], rest[0]), pairs),][::-1]  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #101 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def asProd(p: T.Any) -> Prod:  #105 (line in Coconut source)
    """
    -- resolves placeholders like pure(x) and empty to a Prod (this isn't in
    --  Haskell's)
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _nothing_at_all)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asProd)  #105 (line in Coconut source)


_nothing_at_all: Prod = Alts(())  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #116 (line in Coconut source)

def terminal(test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_1]]) -> Prod[_coconut_typevar_A_1]:  #116 (line in Coconut source)
    """
    terminal :: (t -> Maybe a) -> Prod r e t a
    -- a token that test has Just a result for
    """  #120 (line in Coconut source)
    return Terminal(test)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(terminal)  #116 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #124 (line in Coconut source)

def named(p: Prod[_coconut_typevar_A_2], name: T.Any) -> Prod[_coconut_typevar_A_2]:  #124 (line in Coconut source)
    """
    (<?>) :: Prod r e t a -> e -> Prod r e t a
    named = (<?>)
    -- p, which a Report says was expected as this name
    """  #129 (line in Coconut source)
    return Named(asProd(p), name)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(named)  #124 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: T.Any, name: T.Any) -> Prod:  #133 (line in Coconut source)
    return _coconut_tail_call_of(named)(p, name)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #133 (line in Coconut source)


def alts(options: _coconut.typing.Iterable[Prod]) -> Prod:  #136 (line in Coconut source)
    """
    -- any of these. (Haskell's takes what to do with the results too)
    """  #139 (line in Coconut source)
    _coconut_case_match_to_0 = [one for p in options for one in _options(p)]  #140 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #141 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #141 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #141 (line in Coconut source)
        _coconut_match_set_name_p = _coconut.unmatched  #141 (line in Coconut source)
        p = _coconut.unmatched  #141 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #141 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_case_match_to_0[0]  #141 (line in Coconut source)
        _coconut_case_match_check_0 = True  #141 (line in Coconut source)
    if _coconut_case_match_check_0:  #141 (line in Coconut source)
        p = _coconut_match_set_name_p  #141 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #141 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [p]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
        return p  #141 (line in Coconut source)
    if TYPE_CHECKING:  #142 (line in Coconut source)
        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #142 (line in Coconut source)
    ps = _coconut_case_match_to_0  #142 (line in Coconut source)
    return Alts(tuple(ps))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alts)  #136 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    def _options(p: Prod) -> _coconut.typing.Iterable[Prod]:  #145 (line in Coconut source)
        """The alternatives that a production is made of."""  #145 (line in Coconut source)

        if _coconut.isinstance(p, Alts):  #148 (line in Coconut source)
            _coconut_case_options_0 = p.options  #148 (line in Coconut source)
            return _coconut_case_options_0  #148 (line in Coconut source)
        if _coconut.isinstance(p, _Map) and _coconut.isinstance(p.mapped, Alts) and _coconut.bool():  #149 (line in Coconut source)
            func = p.func  #149 (line in Coconut source)
            _coconut_case_options_1 = p.mapped.options  #149 (line in Coconut source)
            return [p.__fmap__(func) for p in _coconut_case_options_1]  #149 (line in Coconut source)
        return [p,]  #150 (line in Coconut source)


else:  #145 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'Prod', "return": '_coconut.typing.Iterable[Prod]'})  #145 (line in Coconut source)
    def _options(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)
        """The alternatives that a production is made of."""  #145 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #145 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
        if not _coconut_match_check_3:  #148 (line in Coconut source)
            if _coconut_match_args_len == 1:  #148 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Alts):  #148 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Alts and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, Alts, 'Alts', 1)  #148 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #148 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_27[0]  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_3 = True  #148 (line in Coconut source)
            if _coconut_match_check_3:  #148 (line in Coconut source)
                options = _coconut_match_set_name_options  #148 (line in Coconut source)

                return options  #148 (line in Coconut source)

        if not _coconut_match_check_3:  #149 (line in Coconut source)
            if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _Map):  #149 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _Map and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, _Map, '_Map', 2)  #149 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #149 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_29[0]  #149 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29[1]  #149 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_30, Alts):  #149 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Alts and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, Alts, 'Alts', 1)  #149 (line in Coconut source)
                            if _coconut_match_temp_31 is not None:  #149 (line in Coconut source)
                                _coconut_match_set_name_options = _coconut_match_temp_31[0]  #149 (line in Coconut source)
                                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                                    _coconut_match_check_3 = True  #149 (line in Coconut source)
            if _coconut_match_check_3:  #149 (line in Coconut source)
                func = _coconut_match_set_name_func  #149 (line in Coconut source)
                options = _coconut_match_set_name_options  #149 (line in Coconut source)

                return [p.__fmap__(func) for p in options]  #149 (line in Coconut source)

        if not _coconut_match_check_3:  #150 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #150 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_32  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_3 = True  #150 (line in Coconut source)
            if _coconut_match_check_3:  #150 (line in Coconut source)
                p = _coconut_match_set_name_p  #150 (line in Coconut source)

                return [p,]  #150 (line in Coconut source)



        if _coconut_match_check_3 is False:  #145 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _options', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #153 (line in Coconut source)

def nonterminal(production: _coconut.typing.Callable[[], Prod[_coconut_typevar_A_3]]) -> Prod[_coconut_typevar_A_3]:  #153 (line in Coconut source)
    """
    nonterminal(production) is a Prod whose production can use it, or others
    that aren't defined yet, since production is only called when the grammar
    is used. (It's a decorator, and isn't in Haskell, where that takes mdo.)
    """  #158 (line in Coconut source)
    found: T.List[Prod] = []  #159 (line in Coconut source)

    def once() -> Prod:  #161 (line in Coconut source)
        if not found:  #162 (line in Coconut source)
            found.append(asProd(production()))  # NOQA (the parser's own state)  #163 (line in Coconut source)
        return found[0]  #164 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(once, None, lambda: {"Prod": lambda: Prod})  #161 (line in Coconut source)


    return NonTerminal(once)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonterminal)  #153 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #169 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #177 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #179 (line in Coconut source)
if TYPE_CHECKING:  #169 (line in Coconut source)
    class _coconut_data_fields_Grammar(_coconut.typing.Tuple['_coconut_typevar_A_4'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #169 (line in Coconut source)
        __match_args__ = ('result',)  #169 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_A_4'):  #169 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #169 (line in Coconut source)
        @_coconut.property  #169 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_4':  #169 (line in Coconut source)
            raise _coconut.NotImplementedError()  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    class _coconut_data_fields_Grammar(_coconut.NamedTuple("Grammar", [("result", '_coconut_typevar_A_4')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #169 (line in Coconut source)
        __slots__ = ()  #169 (line in Coconut source)
class Grammar(_coconut_data_fields_Grammar[_coconut_typevar_A_4], Monadic[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #169 (line in Coconut source)
    """
    data Grammar r a
    -- something, usually a Prod, that's made with rules
    """  #173 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('result',)  #169 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #169 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #169 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        result: _coconut_typevar_A_4  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #169 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #169 (line in Coconut source)
        __iter_getitem__ = None  #169 (line in Coconut source)

    @staticmethod  #174 (line in Coconut source)
    def __pure__(x: T.Any) -> Grammar:  #175 (line in Coconut source)
        return Grammar(x)  #175 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2]) -> Grammar[_coconut_typevar_B_2]:  #177 (line in Coconut source)
        return Grammar(func(self.result))  #177 (line in Coconut source)


    def __bind__(  #179 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_4], Grammar[_coconut_typevar_B_3]]) -> Grammar[_coconut_typevar_B_3]:  #180 (line in Coconut source)
        return T.cast(  #179 (line in Coconut source)
            Grammar, (asTypeOf)(func(self.result), self))  #180 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #179 (line in Coconut source)

def rule(p: _coconut.typing.Union[Prod, (_coconut.typing.Callable[[], Prod])]) -> Grammar[Prod]:  #184 (line in Coconut source)
    """
    rule :: Prod r e t a -> Grammar r (Prod r e t a)
    -- a new nonterminal. For one that's in its own production, with mfix, p
    --  is a function: mfix(xs => rule(() => pure(None) <|> xs() <* token("x")))
    """  #189 (line in Coconut source)
    return Grammar(nonterminal(p if (callable)(p) else lambda: p))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rule)  #184 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #193 (line in Coconut source)

def runGrammar(grammar: _coconut.typing.Union[Grammar[Prod[_coconut_typevar_A_5]], Prod[_coconut_typevar_A_5]]) -> Prod[_coconut_typevar_A_5]:  #193 (line in Coconut source)
    """
    -- the Prod that a grammar makes (a Prod is one already)
    """  #196 (line in Coconut source)
    return grammar.result if (_coconut.isinstance)(grammar, Grammar) else grammar  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGrammar)  #193 (line in Coconut source)


__all__ = [  #200 (line in Coconut source)
    "nonterminal",  #201 (line in Coconut source)
    "Prod",  #202 (line in Coconut source)
    "asProd",  #203 (line in Coconut source)
    "terminal",  #204 (line in Coconut source)
    "named",  #205 (line in Coconut source)
    "alts",  #206 (line in Coconut source)
    "Grammar",  #207 (line in Coconut source)
    "rule",  #208 (line in Coconut source)
    "runGrammar", "_coconut_op_U3c_U3f_U3e",  #209 (line in Coconut source)
    "Terminal",  #211 (line in Coconut source)
    "NonTerminal",  #212 (line in Coconut source)
    "Alts",  #213 (line in Coconut source)
    "Named"]  #214 (line in Coconut source)
