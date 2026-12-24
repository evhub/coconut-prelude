#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1cfc57bb

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Refined/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Refined (the refined package): values that satisfy a predicate, which is part
of their type.

    from prelude.Refined import FromTo, Refined, refine

    type Port = Refined[FromTo, int]

    port = refine(FromTo(1, 65535), 8080)      # Right(Refined(FromTo(1, 65535), 8080))
    refine(FromTo(1, 65535), 0)                # Left(...)

    def listen(port: Port) -> IO[Unit] = ... unrefine(port) ...

In Haskell a predicate is a type, so refine finds it from the type it's to
give; here it's a value, given first, and a Refined holds it. For your own, make
a data type with a __validate__ method, which gives nothing for a value that's
fine (success), or Just a RefineException (throwRefineOtherException):

    data Palindrome():
        def __validate__(self, s: str) -> Maybe[RefineException] =
            success if s == s[::-1] else throwRefineOtherException(self, "not a palindrome")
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



import math as _math  #24 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #25 (line in Coconut source)

from prelude.base.classes import fmap  #27 (line in Coconut source)
from prelude.base.classes import noInstance  #27 (line in Coconut source)
from prelude.base.classes import pure  #27 (line in Coconut source)
from prelude.base.foldable import length  #28 (line in Coconut source)
from prelude.base.foldable import toList  #28 (line in Coconut source)
from prelude.base.instances import defines  #29 (line in Coconut source)
from prelude.base.instances import method  #29 (line in Coconut source)
from prelude.base.num import even  #30 (line in Coconut source)
from prelude.base.num import odd  #30 (line in Coconut source)
from prelude.base.show import show  #31 (line in Coconut source)
from prelude.base.types import Either  #32 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import Left  #32 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import Nothing  #32 (line in Coconut source)
from prelude.base.types import Right  #32 (line in Coconut source)
from prelude.base.types import either  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #33 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #34 (line in Coconut source)
from prelude.Control.Monad.Fail import fail  #35 (line in Coconut source)
from prelude.Data.These import That  #36 (line in Coconut source)
from prelude.Data.These import These  #36 (line in Coconut source)
from prelude.Data.These import This  #36 (line in Coconut source)
from prelude.Data.These import mergeTheseWith  #36 (line in Coconut source)


# What's wrong with a value:


class RefineException(Exception):  #42 (line in Coconut source)
    """
    data RefineException
    -- raised by refineThrow, and what refine gives in a Left. Its str is a
    --  tree of what went wrong.
    """  #47 (line in Coconut source)
    @property  #48 (line in Coconut source)
    def predicate(self) -> T.Any:  #49 (line in Coconut source)
        return self.args[0]  #49 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #51 (line in Coconut source)
        return type(self) is type(other) and self.args == other.args  #51 (line in Coconut source)


    def __hash__(self) -> int:  #53 (line in Coconut source)
        return hash((type(self), self.args))  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __str__(self) -> str:  #55 (line in Coconut source)
        return _coconut_tail_call_of(displayRefineException)(self)  #55 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #55 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #55 (line in Coconut source)

class RefineNotException(RefineException):  #58 (line in Coconut source)
    """
    RefineNotException :: TypeRep -> RefineException
    -- the predicate, Not(p)
    """  #62 (line in Coconut source)


class RefineAndException(RefineException):  #65 (line in Coconut source)
    """
    RefineAndException :: TypeRep -> These RefineException RefineException -> RefineException
    """  #68 (line in Coconut source)


class RefineOrException(RefineException):  #71 (line in Coconut source)
    """
    RefineOrException :: TypeRep -> RefineException -> RefineException -> RefineException
    """  #74 (line in Coconut source)


class RefineXorException(RefineException):  #77 (line in Coconut source)
    """
    RefineXorException :: TypeRep -> Maybe (RefineException, RefineException) -> RefineException
    -- Nothing if both held
    """  #81 (line in Coconut source)


class RefineOtherException(RefineException):  #84 (line in Coconut source)
    """
    RefineOtherException :: TypeRep -> Text -> RefineException
    """  #87 (line in Coconut source)


class RefineSomeException(RefineException):  #90 (line in Coconut source)
    """
    RefineSomeException :: TypeRep -> SomeException -> RefineException
    """  #93 (line in Coconut source)


def displayRefineException(e: RefineException) -> str:  #96 (line in Coconut source)
    """
    displayRefineException :: RefineException -> String
    """  #99 (line in Coconut source)
    return "".join((line + "\n" for line in _shown("  ", "", "", e)))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayRefineException)  #96 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    def _shown(margin: str, arm: str, tie: str, e: RefineException) -> T.List[str]:  #103 (line in Coconut source)
        """The lines of a tree of exceptions, given what goes before the first (the margin, the branch, and a dash)."""  #103 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(RefineNotException, _coconut.typing.cast(RefineNotException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #106 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_0):  #106 (line in Coconut source)
            _coconut_case_e_0 = e  #106 (line in Coconut source)
            return [f"{margin}{arm}{tie}The predicate ({show(_coconut_case_e_0.predicate)}) does not hold",]  #107 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(RefineOtherException, _coconut.typing.cast(RefineOtherException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #108 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_1):  #108 (line in Coconut source)
            _coconut_case_e_1 = e  #108 (line in Coconut source)
            return [f"{margin}{arm}{tie}The predicate ({show(_coconut_case_e_1.predicate)}) failed with the message: {_coconut_case_e_1.args[1]}",]  #109 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(RefineSomeException, _coconut.typing.cast(RefineSomeException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_2):  #110 (line in Coconut source)
            _coconut_case_e_2 = e  #110 (line in Coconut source)
            return [f"{margin}{arm}{tie}The predicate ({show(_coconut_case_e_2.predicate)}) failed with the exception: {_coconut_case_e_2.args[1]}",]  #111 (line in Coconut source)
        if not _children(e):  #112 (line in Coconut source)
            return [f"{margin}{arm}{tie}The predicate ({show(e.predicate)}) does not hold, because both predicates were satisfied",]  #113 (line in Coconut source)
        _coconut_case_e_3 = _coconut_sentinel  #115 (line in Coconut source)
        children = _children(_coconut_case_e_3)  #116 (line in Coconut source)
        inner = margin + ("" if not arm else "    " if arm == "└" else "│   ")  #117 (line in Coconut source)
        arms = ["├",] * (len(children) - 1) + ["└",]  #118 (line in Coconut source)
        return [  #119 (line in Coconut source)
            f"{margin}{arm}{tie}{show(_coconut_case_e_3.predicate)}",  #120 (line in Coconut source)
            *(line for child_arm, child in zip(arms, children) for line in _shown(inner, child_arm, "── ", child))]  #121 (line in Coconut source)


else:  #103 (line in Coconut source)
    @_coconut_match_params('0 margin, arm, tie, e', {"margin": 'str', "arm": 'str', "tie": 'str', "e": 'RefineException', "return": 'T.List[str]'})  #103 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """The lines of a tree of exceptions, given what goes before the first (the margin, the branch, and a dash)."""  #103 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #103 (line in Coconut source)
        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("margin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arm" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tie" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("e" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("margin")  #106 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arm")  #106 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tie")  #106 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("e")  #106 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_temp_0  #106 (line in Coconut source)
                _coconut_match_set_name_arm = _coconut_match_temp_1  #106 (line in Coconut source)
                _coconut_match_set_name_tie = _coconut_match_temp_2  #106 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, RefineNotException):  #106 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_3  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #106 (line in Coconut source)
                arm = _coconut_match_set_name_arm  #106 (line in Coconut source)
                tie = _coconut_match_set_name_tie  #106 (line in Coconut source)
                e = _coconut_match_set_name_e  #106 (line in Coconut source)

                return [f"{margin}{arm}{tie}The predicate ({show(e.predicate)}) does not hold",]  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("margin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arm" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tie" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("e" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("margin")  #108 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arm")  #108 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tie")  #108 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("e")  #108 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_temp_4  #108 (line in Coconut source)
                _coconut_match_set_name_arm = _coconut_match_temp_5  #108 (line in Coconut source)
                _coconut_match_set_name_tie = _coconut_match_temp_6  #108 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, RefineOtherException):  #108 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_7  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #108 (line in Coconut source)
                arm = _coconut_match_set_name_arm  #108 (line in Coconut source)
                tie = _coconut_match_set_name_tie  #108 (line in Coconut source)
                e = _coconut_match_set_name_e  #108 (line in Coconut source)

                return [f"{margin}{arm}{tie}The predicate ({show(e.predicate)}) failed with the message: {e.args[1]}",]  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("margin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arm" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tie" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("e" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("margin")  #110 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arm")  #110 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tie")  #110 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("e")  #110 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_temp_8  #110 (line in Coconut source)
                _coconut_match_set_name_arm = _coconut_match_temp_9  #110 (line in Coconut source)
                _coconut_match_set_name_tie = _coconut_match_temp_10  #110 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, RefineSomeException):  #110 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_11  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #110 (line in Coconut source)
                arm = _coconut_match_set_name_arm  #110 (line in Coconut source)
                tie = _coconut_match_set_name_tie  #110 (line in Coconut source)
                e = _coconut_match_set_name_e  #110 (line in Coconut source)

                return [f"{margin}{arm}{tie}The predicate ({show(e.predicate)}) failed with the exception: {e.args[1]}",]  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("margin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arm" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tie" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("e" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("margin")  #112 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arm")  #112 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tie")  #112 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("e")  #112 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_temp_12  #112 (line in Coconut source)
                _coconut_match_set_name_arm = _coconut_match_temp_13  #112 (line in Coconut source)
                _coconut_match_set_name_tie = _coconut_match_temp_14  #112 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_15  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #112 (line in Coconut source)
                arm = _coconut_match_set_name_arm  #112 (line in Coconut source)
                tie = _coconut_match_set_name_tie  #112 (line in Coconut source)
                e = _coconut_match_set_name_e  #112 (line in Coconut source)
                if not _children(e):  #112 (line in Coconut source)

                    return [f"{margin}{arm}{tie}The predicate ({show(e.predicate)}) does not hold, because both predicates were satisfied",]  #113 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut_match_check_0 = False  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("margin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arm" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tie" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("e" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("margin")  #115 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arm")  #115 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tie")  #115 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("e")  #115 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_temp_16  #115 (line in Coconut source)
                _coconut_match_set_name_arm = _coconut_match_temp_17  #115 (line in Coconut source)
                _coconut_match_set_name_tie = _coconut_match_temp_18  #115 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_19  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #115 (line in Coconut source)
                arm = _coconut_match_set_name_arm  #115 (line in Coconut source)
                tie = _coconut_match_set_name_tie  #115 (line in Coconut source)
                e = _coconut_match_set_name_e  #115 (line in Coconut source)

                children = _children(e)  #116 (line in Coconut source)
                inner = margin + ("" if not arm else "    " if arm == "└" else "│   ")  #117 (line in Coconut source)
                arms = ["├",] * (len(children) - 1) + ["└",]  #118 (line in Coconut source)
                return [f"{margin}{arm}{tie}{show(e.predicate)}",  #120 (line in Coconut source)
                    *(line for child_arm, child in zip(arms, children) for line in _shown(inner, child_arm, "── ", child))]  #121 (line in Coconut source)



        if _coconut_match_check_0 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown:', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _children(e: RefineException) -> T.List[RefineException]:  #125 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(RefineAndException, _coconut.typing.cast(RefineAndException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #127 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_3):  #127 (line in Coconut source)
            _coconut_case_e_4 = e  #127 (line in Coconut source)
            return mergeTheseWith(_one, _one, (_coconut.operator.add), _coconut_case_e_4.args[1])  #127 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(RefineOrException, _coconut.typing.cast(RefineOrException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #128 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_4):  #128 (line in Coconut source)
            _coconut_case_e_5 = e  #128 (line in Coconut source)
            return list(_coconut_case_e_5.args[1:])  #128 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(RefineXorException, _coconut.typing.cast(RefineXorException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #129 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_5):  #129 (line in Coconut source)
            _coconut_case_e_6 = e  #129 (line in Coconut source)
            return list(_coconut_case_e_6.args[1].x) if (isinstance)(_coconut_case_e_6.args[1], Just) else []  #129 (line in Coconut source)
        return []  #130 (line in Coconut source)


else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'RefineException', "return": 'T.List[RefineException]'})  #126 (line in Coconut source)
    def _children(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #125 (line in Coconut source)
        if not _coconut_match_check_1:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #127 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, RefineAndException):  #127 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_20  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_1 = True  #127 (line in Coconut source)
            if _coconut_match_check_1:  #127 (line in Coconut source)
                e = _coconut_match_set_name_e  #127 (line in Coconut source)

                return _coconut_tail_call_of(mergeTheseWith)(_one, _one, (_coconut.operator.add), e.args[1])  #127 (line in Coconut source)

        if not _coconut_match_check_1:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #128 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_21, RefineOrException):  #128 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_21  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_1 = True  #128 (line in Coconut source)
            if _coconut_match_check_1:  #128 (line in Coconut source)
                e = _coconut_match_set_name_e  #128 (line in Coconut source)

                return list(e.args[1:])  #128 (line in Coconut source)

        if not _coconut_match_check_1:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #129 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, RefineXorException):  #129 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_22  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                e = _coconut_match_set_name_e  #129 (line in Coconut source)

                return list(e.args[1].x) if (isinstance)(e.args[1], Just) else []  #129 (line in Coconut source)

        if not _coconut_match_check_1:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_1 = True  #130 (line in Coconut source)
            if _coconut_match_check_1:  #130 (line in Coconut source)

                return []  #130 (line in Coconut source)



        if _coconut_match_check_1 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _children:', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #133 (line in Coconut source)

def _one(x: _coconut_typevar_A_0) -> T.List[_coconut_typevar_A_0]:  #133 (line in Coconut source)
    return [x,]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one)  #133 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def throwRefineOtherException(predicate: T.Any, message: str) -> Maybe[RefineException]:  #136 (line in Coconut source)
    """
    throwRefineOtherException :: TypeRep -> Text -> Maybe RefineException
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(Just)(RefineOtherException(predicate, message))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwRefineOtherException)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def throwRefineSomeException(predicate: T.Any, e: BaseException) -> Maybe[RefineException]:  #143 (line in Coconut source)
    """
    throwRefineSomeException :: TypeRep -> SomeException -> Maybe RefineException
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(Just)(RefineSomeException(predicate, e))  #147 (line in Coconut source)


#: success :: Maybe RefineException
if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwRefineSomeException)  #143 (line in Coconut source)


success: Maybe[RefineException] = nothing  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _check(holds: bool, predicate: T.Any, message: str) -> Maybe[RefineException]:  #154 (line in Coconut source)
    if holds:  #155 (line in Coconut source)
        return success  #155 (line in Coconut source)
    return _coconut_tail_call_of(throwRefineOtherException)(predicate, message)  #155 (line in Coconut source)


# Refined values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #154 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #161 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #161 (line in Coconut source)
if TYPE_CHECKING:  #161 (line in Coconut source)
    class _coconut_data_fields_Refined(_coconut.typing.Tuple['_coconut_typevar_P_0', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_A_1]):  #161 (line in Coconut source)
        __match_args__ = ('predicate', 'value')  #161 (line in Coconut source)
        def __new__(cls, predicate: '_coconut_typevar_P_0', value: '_coconut_typevar_A_1'):  #161 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #161 (line in Coconut source)
        @_coconut.property  #161 (line in Coconut source)
        def predicate(self) -> '_coconut_typevar_P_0':  #161 (line in Coconut source)
            raise _coconut.NotImplementedError()  #161 (line in Coconut source)
        @_coconut.property  #161 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_1':  #161 (line in Coconut source)
            raise _coconut.NotImplementedError()  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    class _coconut_data_fields_Refined(_coconut.typing.NamedTuple("Refined", [("predicate", '_coconut_typevar_P_0'), ("value", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_A_1]):  #161 (line in Coconut source)
        __slots__ = ()  #161 (line in Coconut source)
class Refined(_coconut_data_fields_Refined[_coconut_typevar_P_0, _coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_A_1]):  #161 (line in Coconut source)
    """
    newtype Refined p x
    -- make one with refine, which checks the value
    """  #165 (line in Coconut source)


    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('predicate', 'value')  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        predicate: _coconut_typevar_P_0  #161 (line in Coconut source)
        value: _coconut_typevar_A_1  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (predicate, value,) = _coconut.data_field_getters(2)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('predicate', 'value'))  #161 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #168 (line in Coconut source)

def unrefine(r: Refined[T.Any, _coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #168 (line in Coconut source)
    """
    unrefine :: Refined p x -> x
    """  #171 (line in Coconut source)
    return r.value  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unrefine)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def validate(predicate: T.Any, x: T.Any) -> Maybe[RefineException]:  #175 (line in Coconut source)
    """
    validate :: Predicate p x => Proxy p -> x -> Maybe RefineException
    """  #178 (line in Coconut source)
    if (defines)(predicate, "__validate__"):  #179 (line in Coconut source)
        return _coconut_tail_call_of(method(predicate, "__validate__"))(x)  #179 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("Predicate", predicate)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validate)  #175 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #182 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #182 (line in Coconut source)

def reifyPredicate(predicate: _coconut_typevar_P_1, x: _coconut_typevar_A_3) -> bool:  #182 (line in Coconut source)
    """
    reifyPredicate :: Predicate p a => a -> Bool
    """  #185 (line in Coconut source)
    return (isinstance)(validate(predicate, x), Nothing)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reifyPredicate)  #182 (line in Coconut source)


if TYPE_CHECKING:  #189 (line in Coconut source)
    _coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #189 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def _refined(e: Maybe[RefineException], predicate: _coconut_typevar_P_2, x: _coconut_typevar_A_4) -> Either[RefineException, Refined[_coconut_typevar_P_2, _coconut_typevar_A_4]]:  #189 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #189 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(e, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #189 (line in Coconut source)
                pass  #189 (line in Coconut source)
            else:  #189 (line in Coconut source)
                _coconut.match_must_be_total(e)  #189 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        if _coconut.isinstance(e, Just):  #191 (line in Coconut source)
            _coconut_case_e_7 = _coconut.fields_of(Just)(e)[0]  #191 (line in Coconut source)
            return Left(_coconut_case_e_7)  #191 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_6):  #192 (line in Coconut source)
            return Right(Refined(predicate, x))  #192 (line in Coconut source)


        raise _coconut.NotImplementedError  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    @_coconut_match_params('1 e, predicate, x', {"e": 'Maybe[RefineException]'})  #190 (line in Coconut source)
    def _refined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #189 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
        if not _coconut_match_check_2:  #191 (line in Coconut source)
            if _coconut_match_args_len == 3:  #191 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Just):  #191 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #191 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_24[0]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)
                e = _coconut_match_set_name_e  #191 (line in Coconut source)

                return _coconut_tail_call_of(Left)(e)  #191 (line in Coconut source)

        if not _coconut_match_check_2:  #192 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("predicate" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #192 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("predicate")  #192 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Nothing):  #192 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_25, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #192 (line in Coconut source)
                    _coconut_match_set_name_predicate = _coconut_match_temp_26  #192 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #192 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_2 = True  #192 (line in Coconut source)
            if _coconut_match_check_2:  #192 (line in Coconut source)
                predicate = _coconut_match_set_name_predicate  #192 (line in Coconut source)
                x = _coconut_match_set_name_x  #192 (line in Coconut source)

                return _coconut_tail_call_of(Right)(Refined(predicate, x))  #192 (line in Coconut source)



        if _coconut_match_check_2 is False:  #189 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _refined[P, A]:', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)




_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #195 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def refine(predicate: _coconut_typevar_P_3, x: _coconut_typevar_A_5) -> Either[RefineException, Refined[_coconut_typevar_P_3, _coconut_typevar_A_5]]:  #195 (line in Coconut source)
    """
    refine :: Predicate p x => x -> Either RefineException (Refined p x)
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(_refined)(validate(predicate, x), predicate, x)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refine)  #195 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def refine_(predicate: T.Any, x: _coconut_typevar_A_6) -> Either[RefineException, _coconut_typevar_A_6]:  #202 (line in Coconut source)
    """
    refine_ :: Predicate p x => x -> Either RefineException x
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(T.cast)(Either[RefineException, _coconut_typevar_A_6], (fmap)(unrefine, refine(predicate, x)))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refine_)  #202 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def refineThrow(predicate: T.Any, x: T.Any) -> T.Any:  #209 (line in Coconut source)
    """
    refineThrow :: (Predicate p x, MonadThrow m) => x -> m (Refined p x)
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, pure, refine(predicate, x))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refineThrow)  #209 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def refineFail(predicate: T.Any, x: T.Any) -> T.Any:  #216 (line in Coconut source)
    """
    refineFail :: (Predicate p x, MonadFail m) => x -> m (Refined p x)
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(either)(_coconut_base_compose(str, (fail, 0, False)), pure, refine(predicate, x))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refineFail)  #216 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def refineError(predicate: T.Any, x: T.Any) -> T.Any:  #223 (line in Coconut source)
    """
    refineError :: (Predicate p x, MonadError RefineException m) => x -> m (Refined p x)
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwError, pure, refine(predicate, x))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refineError)  #223 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #230 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #230 (line in Coconut source)

@_coconut_tco  #230 (line in Coconut source)
def refineEither(predicate: _coconut_typevar_P_4, x: _coconut_typevar_A_7) -> Either[Refined[Not[_coconut_typevar_P_4], _coconut_typevar_A_7], Refined[_coconut_typevar_P_4, _coconut_typevar_A_7]]:  #230 (line in Coconut source)
    """
    refineEither :: Predicate p x => x -> Either (Refined (Not p) x) (Refined p x)
    """  #233 (line in Coconut source)
    if reifyPredicate(predicate, x):  #234 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Refined(predicate, x))  #234 (line in Coconut source)
    return _coconut_tail_call_of(Left)(Refined(Not(predicate), x))  #234 (line in Coconut source)


# Logical predicates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refineEither)  #230 (line in Coconut source)


class IdPred(_coconut.collections.namedtuple("IdPred", ())):  #240 (line in Coconut source)
    """
    data IdPred = IdPred
    -- holds for everything
    """  #244 (line in Coconut source)
    __slots__ = ()  #240 (line in Coconut source)
    _coconut_is_data = True  #240 (line in Coconut source)
    __match_args__ = ()  #240 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #240 (line in Coconut source)
    def __eq__(self, other):  #240 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #240 (line in Coconut source)
    def __hash__(self):  #240 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #240 (line in Coconut source)
    if not TYPE_CHECKING:  #240 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #240 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #240 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #240 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #240 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #240 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #240 (line in Coconut source)

    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #245 (line in Coconut source)
        return success  #245 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #245 (line in Coconut source)

_coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #248 (line in Coconut source)
if TYPE_CHECKING:  #248 (line in Coconut source)
    class _coconut_data_fields_Not(_coconut.typing.Tuple['_coconut_typevar_P_5'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_5]):  #248 (line in Coconut source)
        __match_args__ = ('predicate',)  #248 (line in Coconut source)
        def __new__(cls, predicate: '_coconut_typevar_P_5'):  #248 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #248 (line in Coconut source)
        @_coconut.property  #248 (line in Coconut source)
        def predicate(self) -> '_coconut_typevar_P_5':  #248 (line in Coconut source)
            raise _coconut.NotImplementedError()  #248 (line in Coconut source)
else:  #248 (line in Coconut source)
    class _coconut_data_fields_Not(_coconut.typing.NamedTuple("Not", [("predicate", '_coconut_typevar_P_5')]), _coconut.typing.Generic[_coconut_typevar_P_5]):  #248 (line in Coconut source)
        __slots__ = ()  #248 (line in Coconut source)
class Not(_coconut_data_fields_Not[_coconut_typevar_P_5], _coconut.typing.Generic[_coconut_typevar_P_5]):  #248 (line in Coconut source)
    """
    data Not p = Not
    """  #251 (line in Coconut source)

    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('predicate',)  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        predicate: _coconut_typevar_P_5  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (predicate,) = _coconut.data_field_getters(1)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)

    @_coconut_tco  #253 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #253 (line in Coconut source)
        if reifyPredicate(self.predicate, x):  #254 (line in Coconut source)
            return _coconut_tail_call_of(Just)(RefineNotException(self))  #254 (line in Coconut source)
        return success  #254 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('predicate',))  #254 (line in Coconut source)

_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #257 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #257 (line in Coconut source)
if TYPE_CHECKING:  #257 (line in Coconut source)
    class _coconut_data_fields_And(_coconut.typing.Tuple['_coconut_typevar_L_0', '_coconut_typevar_R_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #257 (line in Coconut source)
        __match_args__ = ('left', 'right')  #257 (line in Coconut source)
        def __new__(cls, left: '_coconut_typevar_L_0', right: '_coconut_typevar_R_0'):  #257 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #257 (line in Coconut source)
        @_coconut.property  #257 (line in Coconut source)
        def left(self) -> '_coconut_typevar_L_0':  #257 (line in Coconut source)
            raise _coconut.NotImplementedError()  #257 (line in Coconut source)
        @_coconut.property  #257 (line in Coconut source)
        def right(self) -> '_coconut_typevar_R_0':  #257 (line in Coconut source)
            raise _coconut.NotImplementedError()  #257 (line in Coconut source)
else:  #257 (line in Coconut source)
    class _coconut_data_fields_And(_coconut.typing.NamedTuple("And", [("left", '_coconut_typevar_L_0'), ("right", '_coconut_typevar_R_0')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #257 (line in Coconut source)
        __slots__ = ()  #257 (line in Coconut source)
class And(_coconut_data_fields_And[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #257 (line in Coconut source)
    """
    data And l r = And
    -- && in Haskell's types
    """  #261 (line in Coconut source)

    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ('left', 'right')  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        left: _coconut_typevar_L_0  #257 (line in Coconut source)
        right: _coconut_typevar_R_0  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)

    @_coconut_tco  #263 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #263 (line in Coconut source)
        _coconut_case_match_to_0 = (validate(self.left, x), validate(self.right, x))  #264 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #265 (line in Coconut source)
        if TYPE_CHECKING:  #265 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #265 (line in Coconut source)
            _coconut_match_set_name_l = _coconut_sentinel  #265 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #265 (line in Coconut source)
            l = _coconut_sentinel  #265 (line in Coconut source)
            r = _coconut_sentinel  #265 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #265 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_0[0]  #265 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_0[1]  #265 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_29, Just)) and (_coconut.isinstance(_coconut_match_temp_30, Just)):  #265 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_32 is not None):  #265 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_31[0]  #265 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_32[0]  #265 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #265 (line in Coconut source)
        if _coconut_case_match_check_0:  #265 (line in Coconut source)
            l = _coconut_match_set_name_l  #265 (line in Coconut source)
            r = _coconut_match_set_name_r  #265 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #265 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(l), Just(r)) = Just(RefineAndException(self, These(l, r)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #265 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #265 (line in Coconut source)
            return _coconut_tail_call_of(Just)(RefineAndException(self, These(l, r)))  #265 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #266 (line in Coconut source)
            if not TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #266 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #266 (line in Coconut source)
                if TYPE_CHECKING:  #266 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #266 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #266 (line in Coconut source)
                    e = _coconut_sentinel  #266 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #266 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_case_match_to_0[0]  #266 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, Just):  #266 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Just, 'Just', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #266 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_34[0]  #266 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #266 (line in Coconut source)
                if _coconut_case_match_check_0:  #266 (line in Coconut source)
                    e = _coconut_match_set_name_e  #266 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #266 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(e), _) = Just(RefineAndException(self, This(e)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #266 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #266 (line in Coconut source)
                return _coconut_tail_call_of(Just)(RefineAndException(self, This(e)))  #266 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #267 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #267 (line in Coconut source)
                if TYPE_CHECKING:  #267 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #267 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #267 (line in Coconut source)
                    e = _coconut_sentinel  #267 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #267 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_case_match_to_0[1]  #267 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, Just):  #267 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Just, 'Just', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #267 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_36[0]  #267 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #267 (line in Coconut source)
                if _coconut_case_match_check_0:  #267 (line in Coconut source)
                    e = _coconut_match_set_name_e  #267 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #267 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Just(e)) = Just(RefineAndException(self, That(e)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #267 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #267 (line in Coconut source)
                return _coconut_tail_call_of(Just)(RefineAndException(self, That(e)))  #267 (line in Coconut source)
        return success  #268 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #268 (line in Coconut source)

_coconut_typevar_L_1 = _coconut.typing.TypeVar("_coconut_typevar_L_1", infer_variance=True)  #271 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #271 (line in Coconut source)
if TYPE_CHECKING:  #271 (line in Coconut source)
    class _coconut_data_fields_Or(_coconut.typing.Tuple['_coconut_typevar_L_1', '_coconut_typevar_R_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_1, _coconut_typevar_R_1]):  #271 (line in Coconut source)
        __match_args__ = ('left', 'right')  #271 (line in Coconut source)
        def __new__(cls, left: '_coconut_typevar_L_1', right: '_coconut_typevar_R_1'):  #271 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #271 (line in Coconut source)
        @_coconut.property  #271 (line in Coconut source)
        def left(self) -> '_coconut_typevar_L_1':  #271 (line in Coconut source)
            raise _coconut.NotImplementedError()  #271 (line in Coconut source)
        @_coconut.property  #271 (line in Coconut source)
        def right(self) -> '_coconut_typevar_R_1':  #271 (line in Coconut source)
            raise _coconut.NotImplementedError()  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    class _coconut_data_fields_Or(_coconut.typing.NamedTuple("Or", [("left", '_coconut_typevar_L_1'), ("right", '_coconut_typevar_R_1')]), _coconut.typing.Generic[_coconut_typevar_L_1, _coconut_typevar_R_1]):  #271 (line in Coconut source)
        __slots__ = ()  #271 (line in Coconut source)
class Or(_coconut_data_fields_Or[_coconut_typevar_L_1, _coconut_typevar_R_1], _coconut.typing.Generic[_coconut_typevar_L_1, _coconut_typevar_R_1]):  #271 (line in Coconut source)
    """
    data Or l r = Or
    -- || in Haskell's types
    """  #275 (line in Coconut source)

    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('left', 'right')  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        left: _coconut_typevar_L_1  #271 (line in Coconut source)
        right: _coconut_typevar_R_1  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)

    @_coconut_tco  #277 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #277 (line in Coconut source)
        _coconut_case_match_to_1 = (validate(self.left, x), validate(self.right, x))  #278 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #279 (line in Coconut source)
        if TYPE_CHECKING:  #279 (line in Coconut source)
            _coconut_match_set_name_l = _coconut_sentinel  #279 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #279 (line in Coconut source)
            l = _coconut_sentinel  #279 (line in Coconut source)
            r = _coconut_sentinel  #279 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #279 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_case_match_to_1[0]  #279 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_case_match_to_1[1]  #279 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_37, Just)) and (_coconut.isinstance(_coconut_match_temp_38, Just)):  #279 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, Just, 'Just', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, Just, 'Just', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
                if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #279 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_39[0]  #279 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_40[0]  #279 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #279 (line in Coconut source)
        if _coconut_case_match_check_1:  #279 (line in Coconut source)
            l = _coconut_match_set_name_l  #279 (line in Coconut source)
            r = _coconut_match_set_name_r  #279 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #279 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(l), Just(r)) = Just(RefineOrException(self, l, r))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #279 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #279 (line in Coconut source)
            return _coconut_tail_call_of(Just)(RefineOrException(self, l, r))  #279 (line in Coconut source)
        return success  #280 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #280 (line in Coconut source)

_coconut_typevar_L_2 = _coconut.typing.TypeVar("_coconut_typevar_L_2", infer_variance=True)  #283 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #283 (line in Coconut source)
if TYPE_CHECKING:  #283 (line in Coconut source)
    class _coconut_data_fields_Xor(_coconut.typing.Tuple['_coconut_typevar_L_2', '_coconut_typevar_R_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_2, _coconut_typevar_R_2]):  #283 (line in Coconut source)
        __match_args__ = ('left', 'right')  #283 (line in Coconut source)
        def __new__(cls, left: '_coconut_typevar_L_2', right: '_coconut_typevar_R_2'):  #283 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #283 (line in Coconut source)
        @_coconut.property  #283 (line in Coconut source)
        def left(self) -> '_coconut_typevar_L_2':  #283 (line in Coconut source)
            raise _coconut.NotImplementedError()  #283 (line in Coconut source)
        @_coconut.property  #283 (line in Coconut source)
        def right(self) -> '_coconut_typevar_R_2':  #283 (line in Coconut source)
            raise _coconut.NotImplementedError()  #283 (line in Coconut source)
else:  #283 (line in Coconut source)
    class _coconut_data_fields_Xor(_coconut.typing.NamedTuple("Xor", [("left", '_coconut_typevar_L_2'), ("right", '_coconut_typevar_R_2')]), _coconut.typing.Generic[_coconut_typevar_L_2, _coconut_typevar_R_2]):  #283 (line in Coconut source)
        __slots__ = ()  #283 (line in Coconut source)
class Xor(_coconut_data_fields_Xor[_coconut_typevar_L_2, _coconut_typevar_R_2], _coconut.typing.Generic[_coconut_typevar_L_2, _coconut_typevar_R_2]):  #283 (line in Coconut source)
    """
    data Xor l r = Xor
    """  #286 (line in Coconut source)

    __slots__ = ()  #283 (line in Coconut source)
    _coconut_is_data = True  #283 (line in Coconut source)
    __match_args__ = ('left', 'right')  #283 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #283 (line in Coconut source)
    def __eq__(self, other):  #283 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #283 (line in Coconut source)
    def __hash__(self):  #283 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #283 (line in Coconut source)
    if not TYPE_CHECKING:  #283 (line in Coconut source)
        left: _coconut_typevar_L_2  #283 (line in Coconut source)
        right: _coconut_typevar_R_2  #283 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #283 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #283 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #283 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #283 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #283 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #283 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #283 (line in Coconut source)

    @_coconut_tco  #288 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #288 (line in Coconut source)
        _coconut_case_match_to_2 = (validate(self.left, x), validate(self.right, x))  #289 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #290 (line in Coconut source)
        if TYPE_CHECKING:  #290 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #290 (line in Coconut source)
            _coconut_match_set_name_l = _coconut_sentinel  #290 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #290 (line in Coconut source)
            l = _coconut_sentinel  #290 (line in Coconut source)
            r = _coconut_sentinel  #290 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #290 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_case_match_to_2[0]  #290 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_case_match_to_2[1]  #290 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_41, Just)) and (_coconut.isinstance(_coconut_match_temp_42, Just)):  #290 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, Just, 'Just', 1)  # type: _coconut_matched_fields  #290 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, Just, 'Just', 1)  # type: _coconut_matched_fields  #290 (line in Coconut source)
                if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_44 is not None):  #290 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_43[0]  #290 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_44[0]  #290 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #290 (line in Coconut source)
        if _coconut_case_match_check_2:  #290 (line in Coconut source)
            l = _coconut_match_set_name_l  #290 (line in Coconut source)
            r = _coconut_match_set_name_r  #290 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #290 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(l), Just(r)) = Just(RefineXorException(self, Just((l, r))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #290 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #290 (line in Coconut source)
            return _coconut_tail_call_of(Just)(RefineXorException(self, Just((l, r))))  #290 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #291 (line in Coconut source)
            if TYPE_CHECKING:  #291 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #291 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #291 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_case_match_to_2[0]  #291 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_case_match_to_2[1]  #291 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_45, Nothing)) and (_coconut.isinstance(_coconut_match_temp_46, Nothing)):  #291 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #291 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #291 (line in Coconut source)
                    if (_coconut_match_temp_47 is not None) and (_coconut_match_temp_48 is not None):  #291 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #291 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #291 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Nothing(), Nothing()) = Just(RefineXorException(self, nothing))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #291 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #291 (line in Coconut source)
                return _coconut_tail_call_of(Just)(RefineXorException(self, nothing))  #291 (line in Coconut source)
        return success  #292 (line in Coconut source)


# Numbers:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #292 (line in Coconut source)

class LessThan(_coconut.typing.NamedTuple("LessThan", [("n", '_coconut.typing.Union[int, float]')])):  #298 (line in Coconut source)
    """
    data LessThan n = LessThan
    """  #301 (line in Coconut source)

    __slots__ = ()  #298 (line in Coconut source)
    _coconut_is_data = True  #298 (line in Coconut source)
    __match_args__ = ('n',)  #298 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #298 (line in Coconut source)
    def __eq__(self, other):  #298 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #298 (line in Coconut source)
    def __hash__(self):  #298 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #298 (line in Coconut source)
    if not TYPE_CHECKING:  #298 (line in Coconut source)
        n: _coconut.typing.Union[int, float]  #298 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #298 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #298 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #298 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #298 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #298 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #298 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #298 (line in Coconut source)

    @_coconut_tco  #303 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #303 (line in Coconut source)
        return _coconut_tail_call_of(_check)(x < self.n, self, f"Value is not less than {self.n}")  #304 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #304 (line in Coconut source)

class GreaterThan(_coconut.typing.NamedTuple("GreaterThan", [("n", '_coconut.typing.Union[int, float]')])):  #307 (line in Coconut source)
    """
    data GreaterThan n = GreaterThan
    """  #310 (line in Coconut source)

    __slots__ = ()  #307 (line in Coconut source)
    _coconut_is_data = True  #307 (line in Coconut source)
    __match_args__ = ('n',)  #307 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #307 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #307 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #307 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #307 (line in Coconut source)
    def __eq__(self, other):  #307 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #307 (line in Coconut source)
    def __hash__(self):  #307 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #307 (line in Coconut source)
    if not TYPE_CHECKING:  #307 (line in Coconut source)
        n: _coconut.typing.Union[int, float]  #307 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #307 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #307 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #307 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #307 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #307 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #307 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #307 (line in Coconut source)

    @_coconut_tco  #312 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #312 (line in Coconut source)
        return _coconut_tail_call_of(_check)(x > self.n, self, f"Value is not greater than {self.n}")  #313 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #313 (line in Coconut source)

class From(_coconut.typing.NamedTuple("From", [("n", '_coconut.typing.Union[int, float]')])):  #316 (line in Coconut source)
    """
    data From n = From
    -- at least n
    """  #320 (line in Coconut source)

    __slots__ = ()  #316 (line in Coconut source)
    _coconut_is_data = True  #316 (line in Coconut source)
    __match_args__ = ('n',)  #316 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #316 (line in Coconut source)
    def __eq__(self, other):  #316 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #316 (line in Coconut source)
    def __hash__(self):  #316 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #316 (line in Coconut source)
    if not TYPE_CHECKING:  #316 (line in Coconut source)
        n: _coconut.typing.Union[int, float]  #316 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #316 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #316 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #316 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #316 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #316 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #316 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #316 (line in Coconut source)

    @_coconut_tco  #322 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #322 (line in Coconut source)
        return _coconut_tail_call_of(_check)(x >= self.n, self, f"Value is less than {self.n}")  #323 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #323 (line in Coconut source)

class To(_coconut.typing.NamedTuple("To", [("n", '_coconut.typing.Union[int, float]')])):  #326 (line in Coconut source)
    """
    data To n = To
    -- at most n
    """  #330 (line in Coconut source)

    __slots__ = ()  #326 (line in Coconut source)
    _coconut_is_data = True  #326 (line in Coconut source)
    __match_args__ = ('n',)  #326 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #326 (line in Coconut source)
    def __eq__(self, other):  #326 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #326 (line in Coconut source)
    def __hash__(self):  #326 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #326 (line in Coconut source)
    if not TYPE_CHECKING:  #326 (line in Coconut source)
        n: _coconut.typing.Union[int, float]  #326 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #326 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #326 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #326 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #326 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #326 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #326 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #326 (line in Coconut source)

    @_coconut_tco  #332 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #332 (line in Coconut source)
        return _coconut_tail_call_of(_check)(x <= self.n, self, f"Value is greater than {self.n}")  #333 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #333 (line in Coconut source)

class FromTo(_coconut.typing.NamedTuple("FromTo", [("low", '_coconut.typing.Union[int, float]'), ("high", '_coconut.typing.Union[int, float]')])):  #336 (line in Coconut source)
    """
    data FromTo mn mx = FromTo
    -- including both
    """  #340 (line in Coconut source)

    __slots__ = ()  #336 (line in Coconut source)
    _coconut_is_data = True  #336 (line in Coconut source)
    __match_args__ = ('low', 'high')  #336 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #336 (line in Coconut source)
    def __eq__(self, other):  #336 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #336 (line in Coconut source)
    def __hash__(self):  #336 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #336 (line in Coconut source)
    if not TYPE_CHECKING:  #336 (line in Coconut source)
        low: _coconut.typing.Union[int, float]  #336 (line in Coconut source)
        high: _coconut.typing.Union[int, float]  #336 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #336 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #336 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #336 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #336 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #336 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  #336 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #336 (line in Coconut source)

    @_coconut_tco  #342 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #342 (line in Coconut source)
        return _coconut_tail_call_of(_check)(self.low <= x <= self.high, self, f"Value is out of range (minimum: {self.low}, maximum: {self.high})")  #343 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  #343 (line in Coconut source)

def NegativeFromTo(n: int, m: int) -> FromTo:  #346 (line in Coconut source)
    """
    data NegativeFromTo n m = NegativeFromTo
    -- from -n to m, since the numbers in Haskell's types can't be negative
    """  #350 (line in Coconut source)
    return FromTo(-n, m)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(NegativeFromTo)  #346 (line in Coconut source)


class EqualTo(_coconut.typing.NamedTuple("EqualTo", [("n", 'T.Any')])):  #354 (line in Coconut source)
    """
    data EqualTo n = EqualTo
    """  #357 (line in Coconut source)

    __slots__ = ()  #354 (line in Coconut source)
    _coconut_is_data = True  #354 (line in Coconut source)
    __match_args__ = ('n',)  #354 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #354 (line in Coconut source)
    def __eq__(self, other):  #354 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #354 (line in Coconut source)
    def __hash__(self):  #354 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #354 (line in Coconut source)
    if not TYPE_CHECKING:  #354 (line in Coconut source)
        n: T.Any  #354 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #354 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #354 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #354 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #354 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #354 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #354 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #354 (line in Coconut source)

    @_coconut_tco  #359 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #359 (line in Coconut source)
        return _coconut_tail_call_of(_check)(x == self.n, self, f"Value does not equal {self.n}")  #360 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #360 (line in Coconut source)

class NotEqualTo(_coconut.typing.NamedTuple("NotEqualTo", [("n", 'T.Any')])):  #363 (line in Coconut source)
    """
    data NotEqualTo n = NotEqualTo
    """  #366 (line in Coconut source)

    __slots__ = ()  #363 (line in Coconut source)
    _coconut_is_data = True  #363 (line in Coconut source)
    __match_args__ = ('n',)  #363 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #363 (line in Coconut source)
    def __eq__(self, other):  #363 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #363 (line in Coconut source)
    def __hash__(self):  #363 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #363 (line in Coconut source)
    if not TYPE_CHECKING:  #363 (line in Coconut source)
        n: T.Any  #363 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #363 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #363 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #363 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #363 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #363 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #363 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #363 (line in Coconut source)

    @_coconut_tco  #368 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #368 (line in Coconut source)
        return _coconut_tail_call_of(_check)(x != self.n, self, f"Value does equal {self.n}")  #369 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #369 (line in Coconut source)

class DivisibleBy(_coconut.typing.NamedTuple("DivisibleBy", [("n", 'int')])):  #372 (line in Coconut source)
    """
    data DivisibleBy n = DivisibleBy
    """  #375 (line in Coconut source)

    __slots__ = ()  #372 (line in Coconut source)
    _coconut_is_data = True  #372 (line in Coconut source)
    __match_args__ = ('n',)  #372 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #372 (line in Coconut source)
    def __eq__(self, other):  #372 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #372 (line in Coconut source)
    def __hash__(self):  #372 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #372 (line in Coconut source)
    if not TYPE_CHECKING:  #372 (line in Coconut source)
        n: int  #372 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #372 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #372 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #372 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #372 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #372 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #372 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #372 (line in Coconut source)

    @_coconut_tco  #377 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #377 (line in Coconut source)
        return _coconut_tail_call_of(_check)(x % self.n == 0, self, f"Value is not divisible by {self.n}")  #378 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #378 (line in Coconut source)

class Odd(_coconut.collections.namedtuple("Odd", ())):  #381 (line in Coconut source)
    """
    data Odd = Odd
    """  #384 (line in Coconut source)
    __slots__ = ()  #381 (line in Coconut source)
    _coconut_is_data = True  #381 (line in Coconut source)
    __match_args__ = ()  #381 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #381 (line in Coconut source)
    def __eq__(self, other):  #381 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #381 (line in Coconut source)
    def __hash__(self):  #381 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #381 (line in Coconut source)
    if not TYPE_CHECKING:  #381 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #381 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #381 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #381 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #381 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #381 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #381 (line in Coconut source)

    @_coconut_tco  #385 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #385 (line in Coconut source)
        return _coconut_tail_call_of(_check)(odd(x), self, "Value is not odd.")  #385 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #385 (line in Coconut source)

class Even(_coconut.collections.namedtuple("Even", ())):  #388 (line in Coconut source)
    """
    data Even = Even
    """  #391 (line in Coconut source)
    __slots__ = ()  #388 (line in Coconut source)
    _coconut_is_data = True  #388 (line in Coconut source)
    __match_args__ = ()  #388 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #388 (line in Coconut source)
    def __eq__(self, other):  #388 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #388 (line in Coconut source)
    def __hash__(self):  #388 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #388 (line in Coconut source)
    if not TYPE_CHECKING:  #388 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #388 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #388 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #388 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #388 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #388 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #388 (line in Coconut source)

    @_coconut_tco  #392 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #392 (line in Coconut source)
        return _coconut_tail_call_of(_check)(even(x), self, "Value is not even.")  #392 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #392 (line in Coconut source)

class NaN(_coconut.collections.namedtuple("NaN", ())):  #395 (line in Coconut source)
    """
    data NaN = NaN
    """  #398 (line in Coconut source)

    __slots__ = ()  #395 (line in Coconut source)
    _coconut_is_data = True  #395 (line in Coconut source)
    __match_args__ = ()  #395 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #395 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #395 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #395 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #395 (line in Coconut source)
    def __eq__(self, other):  #395 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #395 (line in Coconut source)
    def __hash__(self):  #395 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #395 (line in Coconut source)
    if not TYPE_CHECKING:  #395 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #395 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #395 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #395 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #395 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #395 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #395 (line in Coconut source)

    @_coconut_tco  #400 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #400 (line in Coconut source)
        return _coconut_tail_call_of(_check)(_math.isnan(x), self, "Value is not IEEE \"not-a-number\" (NaN).")  #401 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #401 (line in Coconut source)

class Infinite(_coconut.collections.namedtuple("Infinite", ())):  #404 (line in Coconut source)
    """
    data Infinite = Infinite
    """  #407 (line in Coconut source)

    __slots__ = ()  #404 (line in Coconut source)
    _coconut_is_data = True  #404 (line in Coconut source)
    __match_args__ = ()  #404 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #404 (line in Coconut source)
    def __eq__(self, other):  #404 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #404 (line in Coconut source)
    def __hash__(self):  #404 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #404 (line in Coconut source)
    if not TYPE_CHECKING:  #404 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #404 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #404 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #404 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #404 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #404 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #404 (line in Coconut source)

    @_coconut_tco  #409 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #409 (line in Coconut source)
        return _coconut_tail_call_of(_check)(_math.isinf(x), self, "Value is not IEEE infinity or negative infinity.")  #410 (line in Coconut source)


#: type Positive = GreaterThan 0

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #410 (line in Coconut source)

Positive: GreaterThan = GreaterThan(0)  #414 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #414 (line in Coconut source)

#: type NonPositive = To 0
NonPositive: To = To(0)  #417 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #417 (line in Coconut source)

#: type Negative = LessThan 0
Negative: LessThan = LessThan(0)  #420 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #420 (line in Coconut source)

#: type NonNegative = From 0
NonNegative: From = From(0)  #423 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #423 (line in Coconut source)

#: type ZeroToOne = FromTo 0 1
ZeroToOne: FromTo = FromTo(0, 1)  #426 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #426 (line in Coconut source)

#: type NonZero = NotEqualTo 0
NonZero: NotEqualTo = NotEqualTo(0)  #429 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #429 (line in Coconut source)


# Containers:


@_coconut_tco  #435 (line in Coconut source)
def _sized(predicate: T.Any, x: T.Any, holds: _coconut.typing.Callable[[int, int], bool], description: str) -> Maybe[RefineException]:  #435 (line in Coconut source)
    size = length(x)  #436 (line in Coconut source)
    kind = "Text" if (isinstance)(x, str) else "ByteString" if (isinstance)(x, bytes) else "Foldable"  #437 (line in Coconut source)
    return _coconut_tail_call_of(_check)(  #438 (line in Coconut source)
        holds(size, predicate.n), predicate, f"Size of {kind} is not {description} {predicate.n}. Size is: {size}")  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sized)  #435 (line in Coconut source)


class SizeLessThan(_coconut.typing.NamedTuple("SizeLessThan", [("n", 'int')])):  #443 (line in Coconut source)
    """
    data SizeLessThan n = SizeLessThan
    """  #446 (line in Coconut source)
    __slots__ = ()  #443 (line in Coconut source)
    _coconut_is_data = True  #443 (line in Coconut source)
    __match_args__ = ('n',)  #443 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #443 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #443 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #443 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #443 (line in Coconut source)
    def __eq__(self, other):  #443 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #443 (line in Coconut source)
    def __hash__(self):  #443 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #443 (line in Coconut source)
    if not TYPE_CHECKING:  #443 (line in Coconut source)
        n: int  #443 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #443 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #443 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #443 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #443 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #443 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #443 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #443 (line in Coconut source)

    @_coconut_tco  #447 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #447 (line in Coconut source)
        return _coconut_tail_call_of(_sized)(self, x, (_coconut.operator.lt), "less than")  #447 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #447 (line in Coconut source)

class SizeGreaterThan(_coconut.typing.NamedTuple("SizeGreaterThan", [("n", 'int')])):  #450 (line in Coconut source)
    """
    data SizeGreaterThan n = SizeGreaterThan
    """  #453 (line in Coconut source)
    __slots__ = ()  #450 (line in Coconut source)
    _coconut_is_data = True  #450 (line in Coconut source)
    __match_args__ = ('n',)  #450 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #450 (line in Coconut source)
    def __eq__(self, other):  #450 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #450 (line in Coconut source)
    def __hash__(self):  #450 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #450 (line in Coconut source)
    if not TYPE_CHECKING:  #450 (line in Coconut source)
        n: int  #450 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #450 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #450 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #450 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #450 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #450 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #450 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #450 (line in Coconut source)

    @_coconut_tco  #454 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #454 (line in Coconut source)
        return _coconut_tail_call_of(_sized)(self, x, (_coconut.operator.gt), "greater than")  #454 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #454 (line in Coconut source)

class SizeEqualTo(_coconut.typing.NamedTuple("SizeEqualTo", [("n", 'int')])):  #457 (line in Coconut source)
    """
    data SizeEqualTo n = SizeEqualTo
    """  #460 (line in Coconut source)
    __slots__ = ()  #457 (line in Coconut source)
    _coconut_is_data = True  #457 (line in Coconut source)
    __match_args__ = ('n',)  #457 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #457 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #457 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #457 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #457 (line in Coconut source)
    def __eq__(self, other):  #457 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #457 (line in Coconut source)
    def __hash__(self):  #457 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #457 (line in Coconut source)
    if not TYPE_CHECKING:  #457 (line in Coconut source)
        n: int  #457 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #457 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #457 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #457 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #457 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #457 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #457 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #457 (line in Coconut source)

    @_coconut_tco  #461 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #461 (line in Coconut source)
        return _coconut_tail_call_of(_sized)(self, x, (_coconut.operator.eq), "equal to")  #461 (line in Coconut source)


#: type Empty = SizeEqualTo 0

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #461 (line in Coconut source)

Empty: SizeEqualTo = SizeEqualTo(0)  #465 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #465 (line in Coconut source)

#: type NonEmpty = SizeGreaterThan 0
NonEmpty: SizeGreaterThan = SizeGreaterThan(0)  #468 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #468 (line in Coconut source)


def _ordered(leq: _coconut.typing.Callable[[T.Any], bool], x: T.Any) -> bool:  #471 (line in Coconut source)
    """Whether leq is true of each pair of neighbors in x."""  #472 (line in Coconut source)
    return (  #473 (line in Coconut source)
        (all)(  #476 (line in Coconut source)
        (map)(leq,  #475 (line in Coconut source)
        windowsof(2, toList(x)))))  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordered)  #471 (line in Coconut source)


class Ascending(_coconut.collections.namedtuple("Ascending", ())):  #480 (line in Coconut source)
    """
    data Ascending = Ascending
    -- each at least the one before it
    """  #484 (line in Coconut source)

    __slots__ = ()  #480 (line in Coconut source)
    _coconut_is_data = True  #480 (line in Coconut source)
    __match_args__ = ()  #480 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #480 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #480 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #480 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #480 (line in Coconut source)
    def __eq__(self, other):  #480 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #480 (line in Coconut source)
    def __hash__(self):  #480 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #480 (line in Coconut source)
    if not TYPE_CHECKING:  #480 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #480 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #480 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #480 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #480 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #480 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #480 (line in Coconut source)

    @_coconut_tco  #486 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #486 (line in Coconut source)
        return _coconut_tail_call_of(_check)(_ordered(lambda p: p[0] <= p[1], x), self, "Foldable is not in ascending order.")  #487 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #487 (line in Coconut source)

class Descending(_coconut.collections.namedtuple("Descending", ())):  #490 (line in Coconut source)
    """
    data Descending = Descending
    """  #493 (line in Coconut source)

    __slots__ = ()  #490 (line in Coconut source)
    _coconut_is_data = True  #490 (line in Coconut source)
    __match_args__ = ()  #490 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #490 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #490 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #490 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #490 (line in Coconut source)
    def __eq__(self, other):  #490 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #490 (line in Coconut source)
    def __hash__(self):  #490 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #490 (line in Coconut source)
    if not TYPE_CHECKING:  #490 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #490 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #490 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #490 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #490 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #490 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #490 (line in Coconut source)

    @_coconut_tco  #495 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #495 (line in Coconut source)
        return _coconut_tail_call_of(_check)(_ordered(lambda p: p[0] >= p[1], x), self, "Foldable is not in descending order.")  #496 (line in Coconut source)


# Weakening:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #496 (line in Coconut source)

if TYPE_CHECKING:  #502 (line in Coconut source)
    def _implies(p: T.Any, q: T.Any) -> bool:  #502 (line in Coconut source)
        """Whether everything that the first predicate holds for, the second does too."""  #502 (line in Coconut source)

        _coconut_case_p_0 = p  #505 (line in Coconut source)
        _coconut_case_q_0 = q  #505 (line in Coconut source)
        if _coconut_case_p_0 == _coconut_case_q_0:  #505 (line in Coconut source)
            return True  #505 (line in Coconut source)
        _coconut_case_item_0 = p  #506 (line in Coconut source)
        _coconut_case_item_1 = q  #506 (line in Coconut source)
        if _coconut.bool():  #506 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, LessThan)  #506 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, LessThan)  #506 (line in Coconut source)
            _coconut_case_n_0 = _coconut_case_item_0.n  #506 (line in Coconut source)
            _coconut_case_m_0 = _coconut_case_item_1.n  #506 (line in Coconut source)
            return _coconut_case_n_0 <= _coconut_case_m_0  #506 (line in Coconut source)
        _coconut_case_item_2 = p  #507 (line in Coconut source)
        _coconut_case_item_3 = q  #507 (line in Coconut source)
        if _coconut.bool():  #507 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, LessThan)  #507 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, To)  #507 (line in Coconut source)
            _coconut_case_n_1 = _coconut_case_item_2.n  #507 (line in Coconut source)
            _coconut_case_m_1 = _coconut_case_item_3.n  #507 (line in Coconut source)
            return _coconut_case_n_1 <= _coconut_case_m_1  #507 (line in Coconut source)
        _coconut_case_item_4 = p  #508 (line in Coconut source)
        _coconut_case_item_5 = q  #508 (line in Coconut source)
        if _coconut.bool():  #508 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, To)  #508 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, To)  #508 (line in Coconut source)
            _coconut_case_n_2 = _coconut_case_item_4.n  #508 (line in Coconut source)
            _coconut_case_m_2 = _coconut_case_item_5.n  #508 (line in Coconut source)
            return _coconut_case_n_2 <= _coconut_case_m_2  #508 (line in Coconut source)
        _coconut_case_item_6 = p  #509 (line in Coconut source)
        _coconut_case_item_7 = q  #509 (line in Coconut source)
        if _coconut.bool():  #509 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, GreaterThan)  #509 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, GreaterThan)  #509 (line in Coconut source)
            _coconut_case_n_3 = _coconut_case_item_6.n  #509 (line in Coconut source)
            _coconut_case_m_3 = _coconut_case_item_7.n  #509 (line in Coconut source)
            return _coconut_case_m_3 <= _coconut_case_n_3  #509 (line in Coconut source)
        _coconut_case_item_8 = p  #510 (line in Coconut source)
        _coconut_case_item_9 = q  #510 (line in Coconut source)
        if _coconut.bool():  #510 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, GreaterThan)  #510 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, From)  #510 (line in Coconut source)
            _coconut_case_n_4 = _coconut_case_item_8.n  #510 (line in Coconut source)
            _coconut_case_m_4 = _coconut_case_item_9.n  #510 (line in Coconut source)
            return _coconut_case_m_4 <= _coconut_case_n_4  #510 (line in Coconut source)
        _coconut_case_item_10 = p  #511 (line in Coconut source)
        _coconut_case_item_11 = q  #511 (line in Coconut source)
        if _coconut.bool():  #511 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, From)  #511 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, From)  #511 (line in Coconut source)
            _coconut_case_n_5 = _coconut_case_item_10.n  #511 (line in Coconut source)
            _coconut_case_m_5 = _coconut_case_item_11.n  #511 (line in Coconut source)
            return _coconut_case_m_5 <= _coconut_case_n_5  #511 (line in Coconut source)
        _coconut_case_item_12 = p  #512 (line in Coconut source)
        _coconut_case_item_13 = q  #512 (line in Coconut source)
        if _coconut.bool():  #512 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, FromTo)  #512 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, FromTo)  #512 (line in Coconut source)
            _coconut_case_n_6 = _coconut_case_item_12.low  #512 (line in Coconut source)
            _coconut_case_m_6 = _coconut_case_item_12.high  #512 (line in Coconut source)
            _coconut_case_p_1 = _coconut_case_item_13.low  #512 (line in Coconut source)
            _coconut_case_q_1 = _coconut_case_item_13.high  #512 (line in Coconut source)
            return _coconut_case_p_1 <= _coconut_case_n_6 and _coconut_case_m_6 <= _coconut_case_q_1  #512 (line in Coconut source)
        _coconut_case_item_14 = p  #513 (line in Coconut source)
        _coconut_case_item_15 = q  #513 (line in Coconut source)
        if _coconut.bool():  #513 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, FromTo)  #513 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, From)  #513 (line in Coconut source)
            _coconut_case_n_7 = _coconut_case_item_14.low  #513 (line in Coconut source)
            _coconut_case_p_2 = _coconut_case_item_15.n  #513 (line in Coconut source)
            return _coconut_case_p_2 <= _coconut_case_n_7  #513 (line in Coconut source)
        _coconut_case_item_16 = p  #514 (line in Coconut source)
        _coconut_case_item_17 = q  #514 (line in Coconut source)
        if _coconut.bool():  #514 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, FromTo)  #514 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, To)  #514 (line in Coconut source)
            _coconut_case_m_7 = _coconut_case_item_16.high  #514 (line in Coconut source)
            _coconut_case_q_2 = _coconut_case_item_17.n  #514 (line in Coconut source)
            return _coconut_case_m_7 <= _coconut_case_q_2  #514 (line in Coconut source)
        _coconut_case_item_18 = p  #515 (line in Coconut source)
        _coconut_case_item_19 = q  #515 (line in Coconut source)
        if _coconut.bool():  #515 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_18, SizeLessThan)  #515 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, SizeLessThan)  #515 (line in Coconut source)
            _coconut_case_n_8 = _coconut_case_item_18.n  #515 (line in Coconut source)
            _coconut_case_m_8 = _coconut_case_item_19.n  #515 (line in Coconut source)
            return _coconut_case_n_8 <= _coconut_case_m_8  #515 (line in Coconut source)
        _coconut_case_item_20 = p  #516 (line in Coconut source)
        _coconut_case_item_21 = q  #516 (line in Coconut source)
        if _coconut.bool():  #516 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, SizeGreaterThan)  #516 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, SizeGreaterThan)  #516 (line in Coconut source)
            _coconut_case_n_9 = _coconut_case_item_20.n  #516 (line in Coconut source)
            _coconut_case_m_9 = _coconut_case_item_21.n  #516 (line in Coconut source)
            return _coconut_case_m_9 <= _coconut_case_n_9  #516 (line in Coconut source)
        return False  #517 (line in Coconut source)


else:  #502 (line in Coconut source)
    @_coconut_match_params('0 p, q', {"p": 'T.Any', "q": 'T.Any', "return": 'bool'})  #502 (line in Coconut source)
    def _implies(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #502 (line in Coconut source)
        """Whether everything that the first predicate holds for, the second does too."""  #502 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #502 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #502 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #502 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #502 (line in Coconut source)
        if not _coconut_match_check_3:  #505 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #505 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #505 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #505 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #505 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_49  #505 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_50  #505 (line in Coconut source)
                if not _coconut_match_kwargs:  #505 (line in Coconut source)
                    _coconut_match_check_3 = True  #505 (line in Coconut source)
            if _coconut_match_check_3:  #505 (line in Coconut source)
                p = _coconut_match_set_name_p  #505 (line in Coconut source)
                q = _coconut_match_set_name_q  #505 (line in Coconut source)
                if p == q:  #505 (line in Coconut source)

                    return True  #505 (line in Coconut source)
                else:  #505 (line in Coconut source)
                    _coconut_match_check_3 = False  #505 (line in Coconut source)

        if not _coconut_match_check_3:  #506 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #506 (line in Coconut source)
            if _coconut_match_args_len == 2:  #506 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #506 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #506 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_51, LessThan)) and (_coconut.isinstance(_coconut_match_temp_52, LessThan)):  #506 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is LessThan and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, LessThan, 'LessThan', 1)  #506 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is LessThan and _coconut.len(_coconut_match_temp_52) == 1 else _coconut_match_data_fields(_coconut_match_temp_52, LessThan, 'LessThan', 1)  #506 (line in Coconut source)
                    if (_coconut_match_temp_53 is not None) and (_coconut_match_temp_54 is not None):  #506 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_53[0]  #506 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_54[0]  #506 (line in Coconut source)
                        if not _coconut_match_kwargs:  #506 (line in Coconut source)
                            _coconut_match_check_3 = True  #506 (line in Coconut source)
            if _coconut_match_check_3:  #506 (line in Coconut source)
                n = _coconut_match_set_name_n  #506 (line in Coconut source)
                m = _coconut_match_set_name_m  #506 (line in Coconut source)

                return n <= m  #506 (line in Coconut source)

        if not _coconut_match_check_3:  #507 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #507 (line in Coconut source)
            if _coconut_match_args_len == 2:  #507 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #507 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1]  #507 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_55, LessThan)) and (_coconut.isinstance(_coconut_match_temp_56, To)):  #507 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is LessThan and _coconut.len(_coconut_match_temp_55) == 1 else _coconut_match_data_fields(_coconut_match_temp_55, LessThan, 'LessThan', 1)  #507 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is To and _coconut.len(_coconut_match_temp_56) == 1 else _coconut_match_data_fields(_coconut_match_temp_56, To, 'To', 1)  #507 (line in Coconut source)
                    if (_coconut_match_temp_57 is not None) and (_coconut_match_temp_58 is not None):  #507 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_57[0]  #507 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_58[0]  #507 (line in Coconut source)
                        if not _coconut_match_kwargs:  #507 (line in Coconut source)
                            _coconut_match_check_3 = True  #507 (line in Coconut source)
            if _coconut_match_check_3:  #507 (line in Coconut source)
                n = _coconut_match_set_name_n  #507 (line in Coconut source)
                m = _coconut_match_set_name_m  #507 (line in Coconut source)

                return n <= m  #507 (line in Coconut source)

        if not _coconut_match_check_3:  #508 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #508 (line in Coconut source)
            if _coconut_match_args_len == 2:  #508 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #508 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1]  #508 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_59, To)) and (_coconut.isinstance(_coconut_match_temp_60, To)):  #508 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is To and _coconut.len(_coconut_match_temp_59) == 1 else _coconut_match_data_fields(_coconut_match_temp_59, To, 'To', 1)  #508 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is To and _coconut.len(_coconut_match_temp_60) == 1 else _coconut_match_data_fields(_coconut_match_temp_60, To, 'To', 1)  #508 (line in Coconut source)
                    if (_coconut_match_temp_61 is not None) and (_coconut_match_temp_62 is not None):  #508 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_61[0]  #508 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_62[0]  #508 (line in Coconut source)
                        if not _coconut_match_kwargs:  #508 (line in Coconut source)
                            _coconut_match_check_3 = True  #508 (line in Coconut source)
            if _coconut_match_check_3:  #508 (line in Coconut source)
                n = _coconut_match_set_name_n  #508 (line in Coconut source)
                m = _coconut_match_set_name_m  #508 (line in Coconut source)

                return n <= m  #508 (line in Coconut source)

        if not _coconut_match_check_3:  #509 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #509 (line in Coconut source)
            if _coconut_match_args_len == 2:  #509 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #509 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1]  #509 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_63, GreaterThan)) and (_coconut.isinstance(_coconut_match_temp_64, GreaterThan)):  #509 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is GreaterThan and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, GreaterThan, 'GreaterThan', 1)  #509 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is GreaterThan and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, GreaterThan, 'GreaterThan', 1)  #509 (line in Coconut source)
                    if (_coconut_match_temp_65 is not None) and (_coconut_match_temp_66 is not None):  #509 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_65[0]  #509 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_66[0]  #509 (line in Coconut source)
                        if not _coconut_match_kwargs:  #509 (line in Coconut source)
                            _coconut_match_check_3 = True  #509 (line in Coconut source)
            if _coconut_match_check_3:  #509 (line in Coconut source)
                n = _coconut_match_set_name_n  #509 (line in Coconut source)
                m = _coconut_match_set_name_m  #509 (line in Coconut source)

                return m <= n  #509 (line in Coconut source)

        if not _coconut_match_check_3:  #510 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #510 (line in Coconut source)
            if _coconut_match_args_len == 2:  #510 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #510 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1]  #510 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_67, GreaterThan)) and (_coconut.isinstance(_coconut_match_temp_68, From)):  #510 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is GreaterThan and _coconut.len(_coconut_match_temp_67) == 1 else _coconut_match_data_fields(_coconut_match_temp_67, GreaterThan, 'GreaterThan', 1)  #510 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is From and _coconut.len(_coconut_match_temp_68) == 1 else _coconut_match_data_fields(_coconut_match_temp_68, From, 'From', 1)  #510 (line in Coconut source)
                    if (_coconut_match_temp_69 is not None) and (_coconut_match_temp_70 is not None):  #510 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_69[0]  #510 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_70[0]  #510 (line in Coconut source)
                        if not _coconut_match_kwargs:  #510 (line in Coconut source)
                            _coconut_match_check_3 = True  #510 (line in Coconut source)
            if _coconut_match_check_3:  #510 (line in Coconut source)
                n = _coconut_match_set_name_n  #510 (line in Coconut source)
                m = _coconut_match_set_name_m  #510 (line in Coconut source)

                return m <= n  #510 (line in Coconut source)

        if not _coconut_match_check_3:  #511 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #511 (line in Coconut source)
            if _coconut_match_args_len == 2:  #511 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0]  #511 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1]  #511 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_71, From)) and (_coconut.isinstance(_coconut_match_temp_72, From)):  #511 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is From and _coconut.len(_coconut_match_temp_71) == 1 else _coconut_match_data_fields(_coconut_match_temp_71, From, 'From', 1)  #511 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_temp_72 if _coconut_type(_coconut_match_temp_72) is From and _coconut.len(_coconut_match_temp_72) == 1 else _coconut_match_data_fields(_coconut_match_temp_72, From, 'From', 1)  #511 (line in Coconut source)
                    if (_coconut_match_temp_73 is not None) and (_coconut_match_temp_74 is not None):  #511 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_73[0]  #511 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_74[0]  #511 (line in Coconut source)
                        if not _coconut_match_kwargs:  #511 (line in Coconut source)
                            _coconut_match_check_3 = True  #511 (line in Coconut source)
            if _coconut_match_check_3:  #511 (line in Coconut source)
                n = _coconut_match_set_name_n  #511 (line in Coconut source)
                m = _coconut_match_set_name_m  #511 (line in Coconut source)

                return m <= n  #511 (line in Coconut source)

        if not _coconut_match_check_3:  #512 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #512 (line in Coconut source)
            if _coconut_match_args_len == 2:  #512 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0]  #512 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1]  #512 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_75, FromTo)) and (_coconut.isinstance(_coconut_match_temp_76, FromTo)):  #512 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_temp_75 if _coconut_type(_coconut_match_temp_75) is FromTo and _coconut.len(_coconut_match_temp_75) == 2 else _coconut_match_data_fields(_coconut_match_temp_75, FromTo, 'FromTo', 2)  #512 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is FromTo and _coconut.len(_coconut_match_temp_76) == 2 else _coconut_match_data_fields(_coconut_match_temp_76, FromTo, 'FromTo', 2)  #512 (line in Coconut source)
                    if (_coconut_match_temp_77 is not None) and (_coconut_match_temp_78 is not None):  #512 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_77[0]  #512 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_77[1]  #512 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_78[0]  #512 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_78[1]  #512 (line in Coconut source)
                        if not _coconut_match_kwargs:  #512 (line in Coconut source)
                            _coconut_match_check_3 = True  #512 (line in Coconut source)
            if _coconut_match_check_3:  #512 (line in Coconut source)
                n = _coconut_match_set_name_n  #512 (line in Coconut source)
                m = _coconut_match_set_name_m  #512 (line in Coconut source)
                p = _coconut_match_set_name_p  #512 (line in Coconut source)
                q = _coconut_match_set_name_q  #512 (line in Coconut source)

                return p <= n and m <= q  #512 (line in Coconut source)

        if not _coconut_match_check_3:  #513 (line in Coconut source)
            if not TYPE_CHECKING:  #513 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], FromTo)) if _coconut_match_args_len == 2 else False  #513 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #513 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #513 (line in Coconut source)
                if _coconut_match_args_len == 2:  #513 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[0]  #513 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_args[1]  #513 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_79, FromTo)) and (_coconut.isinstance(_coconut_match_temp_80, From)):  #513 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is FromTo and _coconut.len(_coconut_match_temp_79) == 2 else _coconut_match_data_fields(_coconut_match_temp_79, FromTo, 'FromTo', 2)  #513 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_temp_80 if _coconut_type(_coconut_match_temp_80) is From and _coconut.len(_coconut_match_temp_80) == 1 else _coconut_match_data_fields(_coconut_match_temp_80, From, 'From', 1)  #513 (line in Coconut source)
                        if (_coconut_match_temp_81 is not None) and (_coconut_match_temp_82 is not None):  #513 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_81[0]  #513 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_82[0]  #513 (line in Coconut source)
                            if not _coconut_match_kwargs:  #513 (line in Coconut source)
                                _coconut_match_check_3 = True  #513 (line in Coconut source)
                if _coconut_match_check_3:  #513 (line in Coconut source)
                    n = _coconut_match_set_name_n  #513 (line in Coconut source)
                    p = _coconut_match_set_name_p  #513 (line in Coconut source)

                    return p <= n  #513 (line in Coconut source)

        if not _coconut_match_check_3:  #514 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #514 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #514 (line in Coconut source)
                if _coconut_match_args_len == 2:  #514 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[0]  #514 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[1]  #514 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_83, FromTo)) and (_coconut.isinstance(_coconut_match_temp_84, To)):  #514 (line in Coconut source)
                        _coconut_match_temp_85 = _coconut_match_temp_83 if _coconut_type(_coconut_match_temp_83) is FromTo and _coconut.len(_coconut_match_temp_83) == 2 else _coconut_match_data_fields(_coconut_match_temp_83, FromTo, 'FromTo', 2)  #514 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_match_temp_84 if _coconut_type(_coconut_match_temp_84) is To and _coconut.len(_coconut_match_temp_84) == 1 else _coconut_match_data_fields(_coconut_match_temp_84, To, 'To', 1)  #514 (line in Coconut source)
                        if (_coconut_match_temp_85 is not None) and (_coconut_match_temp_86 is not None):  #514 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_85[1]  #514 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_86[0]  #514 (line in Coconut source)
                            if not _coconut_match_kwargs:  #514 (line in Coconut source)
                                _coconut_match_check_3 = True  #514 (line in Coconut source)
                if _coconut_match_check_3:  #514 (line in Coconut source)
                    m = _coconut_match_set_name_m  #514 (line in Coconut source)
                    q = _coconut_match_set_name_q  #514 (line in Coconut source)

                    return m <= q  #514 (line in Coconut source)

        if not _coconut_match_check_3:  #515 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #515 (line in Coconut source)
            if _coconut_match_args_len == 2:  #515 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0]  #515 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1]  #515 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_87, SizeLessThan)) and (_coconut.isinstance(_coconut_match_temp_88, SizeLessThan)):  #515 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_temp_87 if _coconut_type(_coconut_match_temp_87) is SizeLessThan and _coconut.len(_coconut_match_temp_87) == 1 else _coconut_match_data_fields(_coconut_match_temp_87, SizeLessThan, 'SizeLessThan', 1)  #515 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is SizeLessThan and _coconut.len(_coconut_match_temp_88) == 1 else _coconut_match_data_fields(_coconut_match_temp_88, SizeLessThan, 'SizeLessThan', 1)  #515 (line in Coconut source)
                    if (_coconut_match_temp_89 is not None) and (_coconut_match_temp_90 is not None):  #515 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_89[0]  #515 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_90[0]  #515 (line in Coconut source)
                        if not _coconut_match_kwargs:  #515 (line in Coconut source)
                            _coconut_match_check_3 = True  #515 (line in Coconut source)
            if _coconut_match_check_3:  #515 (line in Coconut source)
                n = _coconut_match_set_name_n  #515 (line in Coconut source)
                m = _coconut_match_set_name_m  #515 (line in Coconut source)

                return n <= m  #515 (line in Coconut source)

        if not _coconut_match_check_3:  #516 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #516 (line in Coconut source)
            if _coconut_match_args_len == 2:  #516 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0]  #516 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1]  #516 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_91, SizeGreaterThan)) and (_coconut.isinstance(_coconut_match_temp_92, SizeGreaterThan)):  #516 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_temp_91 if _coconut_type(_coconut_match_temp_91) is SizeGreaterThan and _coconut.len(_coconut_match_temp_91) == 1 else _coconut_match_data_fields(_coconut_match_temp_91, SizeGreaterThan, 'SizeGreaterThan', 1)  #516 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_temp_92 if _coconut_type(_coconut_match_temp_92) is SizeGreaterThan and _coconut.len(_coconut_match_temp_92) == 1 else _coconut_match_data_fields(_coconut_match_temp_92, SizeGreaterThan, 'SizeGreaterThan', 1)  #516 (line in Coconut source)
                    if (_coconut_match_temp_93 is not None) and (_coconut_match_temp_94 is not None):  #516 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_93[0]  #516 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_94[0]  #516 (line in Coconut source)
                        if not _coconut_match_kwargs:  #516 (line in Coconut source)
                            _coconut_match_check_3 = True  #516 (line in Coconut source)
            if _coconut_match_check_3:  #516 (line in Coconut source)
                n = _coconut_match_set_name_n  #516 (line in Coconut source)
                m = _coconut_match_set_name_m  #516 (line in Coconut source)

                return m <= n  #516 (line in Coconut source)

        if not _coconut_match_check_3:  #517 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #517 (line in Coconut source)
            if _coconut_match_args_len == 2:  #517 (line in Coconut source)
                if not _coconut_match_kwargs:  #517 (line in Coconut source)
                    _coconut_match_check_3 = True  #517 (line in Coconut source)
            if _coconut_match_check_3:  #517 (line in Coconut source)

                return False  #517 (line in Coconut source)



        if _coconut_match_check_3 is False:  #502 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _implies:', _coconut_match_args, _coconut_match_kwargs)  #502 (line in Coconut source)




_coconut_typevar_P_6 = _coconut.typing.TypeVar("_coconut_typevar_P_6", infer_variance=True)  #520 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #520 (line in Coconut source)

def weaken(predicate: _coconut_typevar_P_6, r: Refined[T.Any, _coconut_typevar_A_8]) -> Refined[_coconut_typevar_P_6, _coconut_typevar_A_8]:  #520 (line in Coconut source)
    """
    weaken :: Weaken from to => Refined from x -> Refined to x
    -- without checking the value, if what's known of it is enough: from
    --  LessThan(5) to LessThan(10). It's a TypeError if it isn't.
    """  #525 (line in Coconut source)
    if not _implies(r.predicate, predicate):  #526 (line in Coconut source)
        raise TypeError(f"weaken: {show(r.predicate)} doesn't imply {show(predicate)}")  #527 (line in Coconut source)
    return Refined(predicate, r.value)  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weaken)  #520 (line in Coconut source)


_coconut_typevar_P_7 = _coconut.typing.TypeVar("_coconut_typevar_P_7", infer_variance=True)  #531 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #531 (line in Coconut source)

def andLeft(r: Refined[And[_coconut_typevar_P_7, T.Any], _coconut_typevar_A_9]) -> Refined[_coconut_typevar_P_7, _coconut_typevar_A_9]:  #531 (line in Coconut source)
    """
    andLeft :: Refined (And l r) x -> Refined l x
    """  #534 (line in Coconut source)
    return Refined(r.predicate.left, r.value)  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(andLeft)  #531 (line in Coconut source)


_coconut_typevar_P_8 = _coconut.typing.TypeVar("_coconut_typevar_P_8", infer_variance=True)  #538 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #538 (line in Coconut source)

def andRight(r: Refined[And[T.Any, _coconut_typevar_P_8], _coconut_typevar_A_10]) -> Refined[_coconut_typevar_P_8, _coconut_typevar_A_10]:  #538 (line in Coconut source)
    """
    andRight :: Refined (And l r) x -> Refined r x
    """  #541 (line in Coconut source)
    return Refined(r.predicate.right, r.value)  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(andRight)  #538 (line in Coconut source)


_coconut_typevar_P_9 = _coconut.typing.TypeVar("_coconut_typevar_P_9", infer_variance=True)  #545 (line in Coconut source)
_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #545 (line in Coconut source)
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #545 (line in Coconut source)

def leftOr(right: _coconut_typevar_Q_0, r: Refined[_coconut_typevar_P_9, _coconut_typevar_A_11]) -> Refined[Or[_coconut_typevar_P_9, _coconut_typevar_Q_0], _coconut_typevar_A_11]:  #545 (line in Coconut source)
    """
    leftOr :: Refined l x -> Refined (Or l r) x
    """  #548 (line in Coconut source)
    return Refined(Or(r.predicate, right), r.value)  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftOr)  #545 (line in Coconut source)


_coconut_typevar_P_10 = _coconut.typing.TypeVar("_coconut_typevar_P_10", infer_variance=True)  #552 (line in Coconut source)
_coconut_typevar_Q_1 = _coconut.typing.TypeVar("_coconut_typevar_Q_1", infer_variance=True)  #552 (line in Coconut source)
_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #552 (line in Coconut source)

def rightOr(left: _coconut_typevar_P_10, r: Refined[_coconut_typevar_Q_1, _coconut_typevar_A_12]) -> Refined[Or[_coconut_typevar_P_10, _coconut_typevar_Q_1], _coconut_typevar_A_12]:  #552 (line in Coconut source)
    """
    rightOr :: Refined r x -> Refined (Or l r) x
    """  #555 (line in Coconut source)
    return Refined(Or(left, r.predicate), r.value)  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightOr)  #552 (line in Coconut source)


_coconut_typevar_P_11 = _coconut.typing.TypeVar("_coconut_typevar_P_11", infer_variance=True)  #559 (line in Coconut source)
_coconut_typevar_Q_2 = _coconut.typing.TypeVar("_coconut_typevar_Q_2", infer_variance=True)  #559 (line in Coconut source)
_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #559 (line in Coconut source)

def weakenAndLeft(predicate: _coconut_typevar_P_11, r: Refined[And[T.Any, _coconut_typevar_Q_2], _coconut_typevar_A_13]) -> Refined[And[_coconut_typevar_P_11, _coconut_typevar_Q_2], _coconut_typevar_A_13]:  #559 (line in Coconut source)
    """
    weakenAndLeft :: Weaken from to => Refined (And from x) a -> Refined (And to x) a
    """  #562 (line in Coconut source)
    return Refined(And(weaken(predicate, andLeft(r)).predicate, r.predicate.right), r.value)  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weakenAndLeft)  #559 (line in Coconut source)


_coconut_typevar_P_12 = _coconut.typing.TypeVar("_coconut_typevar_P_12", infer_variance=True)  #566 (line in Coconut source)
_coconut_typevar_Q_3 = _coconut.typing.TypeVar("_coconut_typevar_Q_3", infer_variance=True)  #566 (line in Coconut source)
_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #566 (line in Coconut source)

def weakenAndRight(predicate: _coconut_typevar_Q_3, r: Refined[And[_coconut_typevar_P_12, T.Any], _coconut_typevar_A_14]) -> Refined[And[_coconut_typevar_P_12, _coconut_typevar_Q_3], _coconut_typevar_A_14]:  #566 (line in Coconut source)
    """
    weakenAndRight :: Weaken from to => Refined (And x from) a -> Refined (And x to) a
    """  #569 (line in Coconut source)
    return Refined(And(r.predicate.left, weaken(predicate, andRight(r)).predicate), r.value)  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weakenAndRight)  #566 (line in Coconut source)


_coconut_typevar_P_13 = _coconut.typing.TypeVar("_coconut_typevar_P_13", infer_variance=True)  #573 (line in Coconut source)
_coconut_typevar_Q_4 = _coconut.typing.TypeVar("_coconut_typevar_Q_4", infer_variance=True)  #573 (line in Coconut source)
_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #573 (line in Coconut source)

def weakenOrLeft(predicate: _coconut_typevar_P_13, r: Refined[Or[T.Any, _coconut_typevar_Q_4], _coconut_typevar_A_15]) -> Refined[Or[_coconut_typevar_P_13, _coconut_typevar_Q_4], _coconut_typevar_A_15]:  #573 (line in Coconut source)
    """
    weakenOrLeft :: Weaken from to => Refined (Or from x) a -> Refined (Or to x) a
    """  #576 (line in Coconut source)
    return Refined(Or(weaken(predicate, Refined(r.predicate.left, r.value)).predicate, r.predicate.right), r.value)  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weakenOrLeft)  #573 (line in Coconut source)


_coconut_typevar_P_14 = _coconut.typing.TypeVar("_coconut_typevar_P_14", infer_variance=True)  #580 (line in Coconut source)
_coconut_typevar_Q_5 = _coconut.typing.TypeVar("_coconut_typevar_Q_5", infer_variance=True)  #580 (line in Coconut source)
_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #580 (line in Coconut source)

def weakenOrRight(predicate: _coconut_typevar_Q_5, r: Refined[Or[_coconut_typevar_P_14, T.Any], _coconut_typevar_A_16]) -> Refined[Or[_coconut_typevar_P_14, _coconut_typevar_Q_5], _coconut_typevar_A_16]:  #580 (line in Coconut source)
    """
    weakenOrRight :: Weaken from to => Refined (Or x from) a -> Refined (Or x to) a
    """  #583 (line in Coconut source)
    return Refined(Or(r.predicate.left, weaken(predicate, Refined(r.predicate.right, r.value)).predicate), r.value)  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weakenOrRight)  #580 (line in Coconut source)


_coconut_typevar_P_15 = _coconut.typing.TypeVar("_coconut_typevar_P_15", infer_variance=True)  #587 (line in Coconut source)
_coconut_typevar_Q_6 = _coconut.typing.TypeVar("_coconut_typevar_Q_6", infer_variance=True)  #587 (line in Coconut source)
_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #587 (line in Coconut source)

@_coconut_tco  #587 (line in Coconut source)
def strengthen(predicate: _coconut_typevar_Q_6, r: Refined[_coconut_typevar_P_15, _coconut_typevar_A_17]) -> Either[RefineException, Refined[And[_coconut_typevar_P_15, _coconut_typevar_Q_6], _coconut_typevar_A_17]]:  #587 (line in Coconut source)
    """
    strengthen :: (Predicate p x, Predicate p' x) => Refined p x -> Either RefineException (Refined (p && p') x)
    """  #590 (line in Coconut source)
    return _coconut_tail_call_of(_refined)(validate(predicate, r.value), And(r.predicate, predicate), r.value)  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strengthen)  #587 (line in Coconut source)


__all__ = [  #594 (line in Coconut source)
    "Refined",  #595 (line in Coconut source)
    "RefineException",  #596 (line in Coconut source)
    "RefineNotException",  #597 (line in Coconut source)
    "RefineAndException",  #598 (line in Coconut source)
    "RefineOrException",  #599 (line in Coconut source)
    "RefineXorException",  #600 (line in Coconut source)
    "RefineOtherException",  #601 (line in Coconut source)
    "RefineSomeException",  #602 (line in Coconut source)
    "displayRefineException",  #603 (line in Coconut source)
    "throwRefineOtherException",  #604 (line in Coconut source)
    "throwRefineSomeException",  #605 (line in Coconut source)
    "success",  #606 (line in Coconut source)
    "unrefine",  #607 (line in Coconut source)
    "validate",  #608 (line in Coconut source)
    "reifyPredicate",  #609 (line in Coconut source)
    "refine",  #610 (line in Coconut source)
    "refine_",  #611 (line in Coconut source)
    "refineThrow",  #612 (line in Coconut source)
    "refineFail",  #613 (line in Coconut source)
    "refineError",  #614 (line in Coconut source)
    "refineEither",  #615 (line in Coconut source)
    "IdPred",  #616 (line in Coconut source)
    "Not",  #617 (line in Coconut source)
    "And",  #618 (line in Coconut source)
    "Or",  #619 (line in Coconut source)
    "Xor",  #620 (line in Coconut source)
    "LessThan",  #621 (line in Coconut source)
    "GreaterThan",  #622 (line in Coconut source)
    "From",  #623 (line in Coconut source)
    "To",  #624 (line in Coconut source)
    "FromTo",  #625 (line in Coconut source)
    "NegativeFromTo",  #626 (line in Coconut source)
    "EqualTo",  #627 (line in Coconut source)
    "NotEqualTo",  #628 (line in Coconut source)
    "DivisibleBy",  #629 (line in Coconut source)
    "Odd",  #630 (line in Coconut source)
    "Even",  #631 (line in Coconut source)
    "NaN",  #632 (line in Coconut source)
    "Infinite",  #633 (line in Coconut source)
    "Positive",  #634 (line in Coconut source)
    "NonPositive",  #635 (line in Coconut source)
    "Negative",  #636 (line in Coconut source)
    "NonNegative",  #637 (line in Coconut source)
    "ZeroToOne",  #638 (line in Coconut source)
    "NonZero",  #639 (line in Coconut source)
    "SizeLessThan",  #640 (line in Coconut source)
    "SizeGreaterThan",  #641 (line in Coconut source)
    "SizeEqualTo",  #642 (line in Coconut source)
    "Empty",  #643 (line in Coconut source)
    "NonEmpty",  #644 (line in Coconut source)
    "Ascending",  #645 (line in Coconut source)
    "Descending",  #646 (line in Coconut source)
    "weaken",  #647 (line in Coconut source)
    "andLeft",  #648 (line in Coconut source)
    "andRight",  #649 (line in Coconut source)
    "leftOr",  #650 (line in Coconut source)
    "rightOr",  #651 (line in Coconut source)
    "weakenAndLeft",  #652 (line in Coconut source)
    "weakenAndRight",  #653 (line in Coconut source)
    "weakenOrLeft",  #654 (line in Coconut source)
    "weakenOrRight",  #655 (line in Coconut source)
    "strengthen"]  #656 (line in Coconut source)
