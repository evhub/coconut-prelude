#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf24b8976

# Compiled with Coconut version 3.4.0-post_dev144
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import math as _math  #24 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)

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
        return (type(self) is type(other) and self.args == other.args)  #52 (line in Coconut source)


    def __hash__(self) -> int:  #55 (line in Coconut source)
        return hash((type(self), self.args))  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __str__(self) -> str:  #57 (line in Coconut source)
        return _coconut_tail_call_of(displayRefineException)(self)  #57 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #57 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #57 (line in Coconut source)

class RefineNotException(RefineException):  #60 (line in Coconut source)
    """
    RefineNotException :: TypeRep -> RefineException
    -- the predicate, Not(p)
    """  #64 (line in Coconut source)


class RefineAndException(RefineException):  #67 (line in Coconut source)
    """
    RefineAndException :: TypeRep -> These RefineException RefineException -> RefineException
    """  #70 (line in Coconut source)


class RefineOrException(RefineException):  #73 (line in Coconut source)
    """
    RefineOrException :: TypeRep -> RefineException -> RefineException -> RefineException
    """  #76 (line in Coconut source)


class RefineXorException(RefineException):  #79 (line in Coconut source)
    """
    RefineXorException :: TypeRep -> Maybe (RefineException, RefineException) -> RefineException
    -- Nothing if both held
    """  #83 (line in Coconut source)


class RefineOtherException(RefineException):  #86 (line in Coconut source)
    """
    RefineOtherException :: TypeRep -> Text -> RefineException
    """  #89 (line in Coconut source)


class RefineSomeException(RefineException):  #92 (line in Coconut source)
    """
    RefineSomeException :: TypeRep -> SomeException -> RefineException
    """  #95 (line in Coconut source)


def displayRefineException(e: RefineException) -> str:  #98 (line in Coconut source)
    """
    displayRefineException :: RefineException -> String
    """  #101 (line in Coconut source)
    return "".join([line + "\n" for line in _shown("  ", "", "", e)])  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayRefineException)  #98 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    def _shown(margin: str, arm: str, tie: str, e: RefineException) -> T.List[str]:  #105 (line in Coconut source)
        """The lines of a tree of exceptions, given what goes before the first (the margin, the branch, and a dash)."""  #105 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(RefineNotException, _coconut.typing.cast(RefineNotException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #108 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_0):  #108 (line in Coconut source)
            _coconut_case_e_0 = e  #108 (line in Coconut source)
            return [f"{margin}{arm}{tie}The predicate ({show(_coconut_case_e_0.predicate)}) does not hold",]  #109 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(RefineOtherException, _coconut.typing.cast(RefineOtherException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_1):  #110 (line in Coconut source)
            _coconut_case_e_1 = e  #110 (line in Coconut source)
            return [  #111 (line in Coconut source)
                f"{margin}{arm}{tie}The predicate ({show(_coconut_case_e_1.predicate)}) failed with the message: {_coconut_case_e_1.args[1]}",]  #112 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(RefineSomeException, _coconut.typing.cast(RefineSomeException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #114 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_2):  #114 (line in Coconut source)
            _coconut_case_e_2 = e  #114 (line in Coconut source)
            return [  #115 (line in Coconut source)
                f"{margin}{arm}{tie}The predicate ({show(_coconut_case_e_2.predicate)}) failed with the exception: {_coconut_case_e_2.args[1]}",]  #116 (line in Coconut source)
        if not _children(e):  #118 (line in Coconut source)
            return [f"{margin}{arm}{tie}The predicate ({show(e.predicate)}) does not hold, because both predicates were satisfied",]  #119 (line in Coconut source)
        _coconut_case_e_3 = _coconut_sentinel  #121 (line in Coconut source)
        children = _children(_coconut_case_e_3)  #122 (line in Coconut source)
        inner = margin + ("" if not arm else "    " if arm == "└" else "│   ")  #123 (line in Coconut source)
        arms = ["├",] * (len(children) - 1) + ["└",]  #124 (line in Coconut source)
        return [  #125 (line in Coconut source)
            f"{margin}{arm}{tie}{show(_coconut_case_e_3.predicate)}", *(  #126 (line in Coconut source)
                line  #128 (line in Coconut source)
                for child_arm, child in zip(arms, children)  #129 (line in Coconut source)
                for line in _shown(inner, child_arm, "── ", child))]  #130 (line in Coconut source)


else:  #105 (line in Coconut source)
    @_coconut_match_params('0 margin, arm, tie, e', {"margin": 'str', "arm": 'str', "tie": 'str', "e": 'RefineException', "return": 'T.List[str]'})  #105 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """The lines of a tree of exceptions, given what goes before the first (the margin, the branch, and a dash)."""  #105 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #105 (line in Coconut source)
        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("margin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arm" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tie" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("e" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("margin")  #108 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arm")  #108 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tie")  #108 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("e")  #108 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_temp_0  #108 (line in Coconut source)
                _coconut_match_set_name_arm = _coconut_match_temp_1  #108 (line in Coconut source)
                _coconut_match_set_name_tie = _coconut_match_temp_2  #108 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, RefineNotException):  #108 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_3  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #108 (line in Coconut source)
                arm = _coconut_match_set_name_arm  #108 (line in Coconut source)
                tie = _coconut_match_set_name_tie  #108 (line in Coconut source)
                e = _coconut_match_set_name_e  #108 (line in Coconut source)

                return [f"{margin}{arm}{tie}The predicate ({show(e.predicate)}) does not hold",]  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("margin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arm" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tie" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("e" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("margin")  #110 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arm")  #110 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tie")  #110 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("e")  #110 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_temp_4  #110 (line in Coconut source)
                _coconut_match_set_name_arm = _coconut_match_temp_5  #110 (line in Coconut source)
                _coconut_match_set_name_tie = _coconut_match_temp_6  #110 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_7, RefineOtherException):  #110 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_7  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #110 (line in Coconut source)
                arm = _coconut_match_set_name_arm  #110 (line in Coconut source)
                tie = _coconut_match_set_name_tie  #110 (line in Coconut source)
                e = _coconut_match_set_name_e  #110 (line in Coconut source)

                return [f"{margin}{arm}{tie}The predicate ({show(e.predicate)}) failed with the message: {e.args[1]}",]  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("margin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arm" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tie" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("e" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("margin")  #114 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arm")  #114 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tie")  #114 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("e")  #114 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_temp_8  #114 (line in Coconut source)
                _coconut_match_set_name_arm = _coconut_match_temp_9  #114 (line in Coconut source)
                _coconut_match_set_name_tie = _coconut_match_temp_10  #114 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_11, RefineSomeException):  #114 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_11  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #114 (line in Coconut source)
                arm = _coconut_match_set_name_arm  #114 (line in Coconut source)
                tie = _coconut_match_set_name_tie  #114 (line in Coconut source)
                e = _coconut_match_set_name_e  #114 (line in Coconut source)

                return [f"{margin}{arm}{tie}The predicate ({show(e.predicate)}) failed with the exception: {e.args[1]}",]  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("margin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arm" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tie" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("e" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("margin")  #118 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arm")  #118 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tie")  #118 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("e")  #118 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_temp_12  #118 (line in Coconut source)
                _coconut_match_set_name_arm = _coconut_match_temp_13  #118 (line in Coconut source)
                _coconut_match_set_name_tie = _coconut_match_temp_14  #118 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_15  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #118 (line in Coconut source)
                arm = _coconut_match_set_name_arm  #118 (line in Coconut source)
                tie = _coconut_match_set_name_tie  #118 (line in Coconut source)
                e = _coconut_match_set_name_e  #118 (line in Coconut source)
                if not _children(e):  #118 (line in Coconut source)

                    return [f"{margin}{arm}{tie}The predicate ({show(e.predicate)}) does not hold, because both predicates were satisfied",]  #119 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut_match_check_0 = False  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("margin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arm" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tie" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("e" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("margin")  #121 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arm")  #121 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tie")  #121 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("e")  #121 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_temp_16  #121 (line in Coconut source)
                _coconut_match_set_name_arm = _coconut_match_temp_17  #121 (line in Coconut source)
                _coconut_match_set_name_tie = _coconut_match_temp_18  #121 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_19  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #121 (line in Coconut source)
                arm = _coconut_match_set_name_arm  #121 (line in Coconut source)
                tie = _coconut_match_set_name_tie  #121 (line in Coconut source)
                e = _coconut_match_set_name_e  #121 (line in Coconut source)

                children = _children(e)  #122 (line in Coconut source)
                inner = margin + ("" if not arm else "    " if arm == "└" else "│   ")  #123 (line in Coconut source)
                arms = ["├",] * (len(children) - 1) + ["└",]  #124 (line in Coconut source)
                return [f"{margin}{arm}{tie}{show(e.predicate)}", *(  #126 (line in Coconut source)
                        line  #128 (line in Coconut source)
                        for child_arm, child in zip(arms, children)  #129 (line in Coconut source)
                        for line in _shown(inner, child_arm, "── ", child))]  #130 (line in Coconut source)



        if _coconut_match_check_0 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def _children(e: RefineException) -> T.List[RefineException]:  #135 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(RefineAndException, _coconut.typing.cast(RefineAndException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_3):  #137 (line in Coconut source)
            _coconut_case_e_4 = e  #137 (line in Coconut source)
            return mergeTheseWith(_one, _one, (_coconut.operator.add), _coconut_case_e_4.args[1])  #137 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(RefineOrException, _coconut.typing.cast(RefineOrException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #138 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_4):  #138 (line in Coconut source)
            _coconut_case_e_5 = e  #138 (line in Coconut source)
            return list(_coconut_case_e_5.args[1:])  #138 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(RefineXorException, _coconut.typing.cast(RefineXorException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #139 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_5):  #140 (line in Coconut source)
            _coconut_case_e_6 = e  #140 (line in Coconut source)
            return (list(_coconut_case_e_6.args[1].x) if (isinstance)(_coconut_case_e_6.args[1], Just) else [])  #140 (line in Coconut source)
        return []  #142 (line in Coconut source)


else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'RefineException', "return": 'T.List[RefineException]'})  #135 (line in Coconut source)
    def _children(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #135 (line in Coconut source)
        if not _coconut_match_check_1:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #137 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_20, RefineAndException):  #137 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_20  #137 (line in Coconut source)
                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                        _coconut_match_check_1 = True  #137 (line in Coconut source)
            if _coconut_match_check_1:  #137 (line in Coconut source)
                e = _coconut_match_set_name_e  #137 (line in Coconut source)

                return _coconut_tail_call_of(mergeTheseWith)(_one, _one, (_coconut.operator.add), e.args[1])  #137 (line in Coconut source)

        if not _coconut_match_check_1:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #138 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_21, RefineOrException):  #138 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_21  #138 (line in Coconut source)
                    if not _coconut_match_kwargs:  #138 (line in Coconut source)
                        _coconut_match_check_1 = True  #138 (line in Coconut source)
            if _coconut_match_check_1:  #138 (line in Coconut source)
                e = _coconut_match_set_name_e  #138 (line in Coconut source)

                return list(e.args[1:])  #138 (line in Coconut source)

        if not _coconut_match_check_1:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #139 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_22, RefineXorException):  #139 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_22  #139 (line in Coconut source)
                    if not _coconut_match_kwargs:  #139 (line in Coconut source)
                        _coconut_match_check_1 = True  #139 (line in Coconut source)
            if _coconut_match_check_1:  #139 (line in Coconut source)
                e = _coconut_match_set_name_e  #139 (line in Coconut source)

                return (list(e.args[1].x) if (isinstance)(e.args[1], Just) else [])  #140 (line in Coconut source)

        if not _coconut_match_check_1:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_1 = True  #142 (line in Coconut source)
            if _coconut_match_check_1:  #142 (line in Coconut source)

                return []  #142 (line in Coconut source)



        if _coconut_match_check_1 is False:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _children', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #145 (line in Coconut source)

def _one(x: _coconut_typevar_A_0) -> T.List[_coconut_typevar_A_0]:  #145 (line in Coconut source)
    return [x,]  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one)  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def throwRefineOtherException(predicate: T.Any, message: str) -> Maybe[RefineException]:  #148 (line in Coconut source)
    """
    throwRefineOtherException :: TypeRep -> Text -> Maybe RefineException
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(Just)(RefineOtherException(predicate, message))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwRefineOtherException)  #148 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def throwRefineSomeException(  #155 (line in Coconut source)
    predicate: T.Any,  #156 (line in Coconut source)
    e: BaseException  #157 (line in Coconut source)
    ) -> Maybe[RefineException]:  #158 (line in Coconut source)
    """
    throwRefineSomeException :: TypeRep -> SomeException -> Maybe RefineException
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(Just)(RefineSomeException(predicate, e))  #162 (line in Coconut source)


#: success :: Maybe RefineException
if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwRefineSomeException)  #155 (line in Coconut source)


success: Maybe[RefineException] = nothing  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _check(holds: bool, predicate: T.Any, message: str) -> Maybe[RefineException]:  #169 (line in Coconut source)
    if holds:  #170 (line in Coconut source)
        return success  #170 (line in Coconut source)
    return _coconut_tail_call_of(throwRefineOtherException)(predicate, message)  #170 (line in Coconut source)


# Refined values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #169 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #176 (line in Coconut source)
if TYPE_CHECKING:  #176 (line in Coconut source)
    class _coconut_data_fields_Refined(_coconut.typing.Tuple['_coconut_typevar_P_0', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_A_1]):  #176 (line in Coconut source)
        __match_args__ = ('predicate', 'value')  #176 (line in Coconut source)
        def __new__(cls, predicate: '_coconut_typevar_P_0', value: '_coconut_typevar_A_1'):  #176 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #176 (line in Coconut source)
        @_coconut.property  #176 (line in Coconut source)
        def predicate(self) -> '_coconut_typevar_P_0':  #176 (line in Coconut source)
            raise _coconut.NotImplementedError()  #176 (line in Coconut source)
        @_coconut.property  #176 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_1':  #176 (line in Coconut source)
            raise _coconut.NotImplementedError()  #176 (line in Coconut source)
else:  #176 (line in Coconut source)
    class _coconut_data_fields_Refined(_coconut.NamedTuple("Refined", [("predicate", '_coconut_typevar_P_0'), ("value", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_A_1]):  #176 (line in Coconut source)
        __slots__ = ()  #176 (line in Coconut source)
class Refined(_coconut_data_fields_Refined[_coconut_typevar_P_0, _coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_A_1]):  #176 (line in Coconut source)
    """
    newtype Refined p x
    -- make one with refine, which checks the value
    """  #180 (line in Coconut source)


    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ('predicate', 'value')  #176 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        predicate: _coconut_typevar_P_0  #176 (line in Coconut source)
        value: _coconut_typevar_A_1  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #176 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (predicate, value,) = _coconut.data_field_getters(2)  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('predicate', 'value'))  #176 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #183 (line in Coconut source)

def unrefine(r: Refined[T.Any, _coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #183 (line in Coconut source)
    """
    unrefine :: Refined p x -> x
    """  #186 (line in Coconut source)
    return r.value  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unrefine)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def validate(predicate: T.Any, x: T.Any) -> Maybe[RefineException]:  #190 (line in Coconut source)
    """
    validate :: Predicate p x => Proxy p -> x -> Maybe RefineException
    """  #193 (line in Coconut source)
    if (defines)(predicate, "__validate__"):  #196 (line in Coconut source)
        return _coconut_tail_call_of(method(predicate, "__validate__"))(x)  #195 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("Predicate", predicate)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validate)  #190 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #201 (line in Coconut source)

def reifyPredicate(predicate: _coconut_typevar_P_1, x: _coconut_typevar_A_3) -> bool:  #201 (line in Coconut source)
    """
    reifyPredicate :: Predicate p a => a -> Bool
    """  #204 (line in Coconut source)
    return (isinstance)(validate(predicate, x), Nothing)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reifyPredicate)  #201 (line in Coconut source)


if TYPE_CHECKING:  #208 (line in Coconut source)
    _coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #208 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def _refined(e: Maybe[RefineException], predicate: _coconut_typevar_P_2, x: _coconut_typevar_A_4) -> Either[RefineException, Refined[_coconut_typevar_P_2, _coconut_typevar_A_4]]:  #208 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #208 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(e, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #208 (line in Coconut source)
                pass  #208 (line in Coconut source)
            else:  #208 (line in Coconut source)
                _coconut.match_must_be_total(e)  #208 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #215 (line in Coconut source)
        if _coconut.isinstance(e, Just):  #214 (line in Coconut source)
            _coconut_case_e_7 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(e))[0]  #214 (line in Coconut source)
            return Left(_coconut_case_e_7)  #214 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #215 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_6):  #215 (line in Coconut source)
            return Right(Refined(predicate, x))  #215 (line in Coconut source)


        raise _coconut.NotImplementedError  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    @_coconut_match_params('1 e, predicate, x', {"e": 'Maybe[RefineException]'})  #208 (line in Coconut source)
    def _refined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
        if not _coconut_match_check_2:  #214 (line in Coconut source)
            if _coconut_match_args_len == 3:  #214 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #214 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_24[0]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_2 = True  #214 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #214 (line in Coconut source)
                        _coconut_match_check_2 = None  #214 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_23, Just, 'Just', 1, ())  #214 (line in Coconut source)
            if _coconut_match_check_2:  #214 (line in Coconut source)
                e = _coconut_match_set_name_e  #214 (line in Coconut source)

                return _coconut_tail_call_of(Left)(e)  #214 (line in Coconut source)

        if not _coconut_match_check_2:  #215 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("predicate" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #215 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("predicate")  #215 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #215 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_25, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                    _coconut_match_set_name_predicate = _coconut_match_temp_26  #215 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #215 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_2 = True  #215 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #215 (line in Coconut source)
                        _coconut_match_check_2 = None  #215 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_25, Nothing, 'Nothing', 0, ())  #215 (line in Coconut source)
            if _coconut_match_check_2:  #215 (line in Coconut source)
                predicate = _coconut_match_set_name_predicate  #215 (line in Coconut source)
                x = _coconut_match_set_name_x  #215 (line in Coconut source)

                return _coconut_tail_call_of(Right)(Refined(predicate, x))  #215 (line in Coconut source)



        if not _coconut_match_check_2:  #208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _refined[P, A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #208 (line in Coconut source)




_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #218 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def refine(predicate: _coconut_typevar_P_3, x: _coconut_typevar_A_5) -> Either[RefineException, Refined[_coconut_typevar_P_3, _coconut_typevar_A_5]]:  #218 (line in Coconut source)
    """
    refine :: Predicate p x => x -> Either RefineException (Refined p x)
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(_refined)(validate(predicate, x), predicate, x)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refine)  #218 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #225 (line in Coconut source)

def refine_(predicate: T.Any, x: _coconut_typevar_A_6) -> Either[RefineException, _coconut_typevar_A_6]:  #225 (line in Coconut source)
    """
    refine_ :: Predicate p x => x -> Either RefineException x
    """  #228 (line in Coconut source)
    return T.cast(Either[RefineException, _coconut_typevar_A_6], (fmap)(unrefine, refine(predicate, x)))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refine_)  #225 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def refineThrow(predicate: T.Any, x: T.Any) -> T.Any:  #232 (line in Coconut source)
    """
    refineThrow :: (Predicate p x, MonadThrow m) => x -> m (Refined p x)
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, pure, refine(predicate, x))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refineThrow)  #232 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def refineFail(predicate: T.Any, x: T.Any) -> T.Any:  #239 (line in Coconut source)
    """
    refineFail :: (Predicate p x, MonadFail m) => x -> m (Refined p x)
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(either)(_coconut_base_compose(str, (fail, 0, False)), pure, refine(predicate, x))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refineFail)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def refineError(predicate: T.Any, x: T.Any) -> T.Any:  #246 (line in Coconut source)
    """
    refineError :: (Predicate p x, MonadError RefineException m) => x -> m (Refined p x)
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwError, pure, refine(predicate, x))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refineError)  #246 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #253 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #256 (line in Coconut source)
def refineEither(predicate: _coconut_typevar_P_4, x: _coconut_typevar_A_7) -> Either[Refined[Not[_coconut_typevar_P_4], _coconut_typevar_A_7], Refined[_coconut_typevar_P_4, _coconut_typevar_A_7]]:  #253 (line in Coconut source)
    """
    refineEither :: Predicate p x => x -> Either (Refined (Not p) x) (Refined p x)
    """  #256 (line in Coconut source)
    if reifyPredicate(predicate, x):  #259 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Refined(predicate, x))  #258 (line in Coconut source)
    return _coconut_tail_call_of(Left)(Refined(Not(predicate), x))  #260 (line in Coconut source)


# Logical predicates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refineEither)  #253 (line in Coconut source)


class IdPred(_coconut.collections.namedtuple("IdPred", ())):  #267 (line in Coconut source)
    """
    data IdPred = IdPred
    -- holds for everything
    """  #271 (line in Coconut source)
    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ()  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)

    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #272 (line in Coconut source)
        return success  #272 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #272 (line in Coconut source)

_coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #275 (line in Coconut source)
if TYPE_CHECKING:  #275 (line in Coconut source)
    class _coconut_data_fields_Not(_coconut.typing.Tuple['_coconut_typevar_P_5'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_5]):  #275 (line in Coconut source)
        __match_args__ = ('predicate',)  #275 (line in Coconut source)
        def __new__(cls, predicate: '_coconut_typevar_P_5'):  #275 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #275 (line in Coconut source)
        @_coconut.property  #275 (line in Coconut source)
        def predicate(self) -> '_coconut_typevar_P_5':  #275 (line in Coconut source)
            raise _coconut.NotImplementedError()  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    class _coconut_data_fields_Not(_coconut.NamedTuple("Not", [("predicate", '_coconut_typevar_P_5')]), _coconut.typing.Generic[_coconut_typevar_P_5]):  #275 (line in Coconut source)
        __slots__ = ()  #275 (line in Coconut source)
class Not(_coconut_data_fields_Not[_coconut_typevar_P_5], _coconut.typing.Generic[_coconut_typevar_P_5]):  #275 (line in Coconut source)
    """
    data Not p = Not
    """  #278 (line in Coconut source)

    __slots__ = ()  #275 (line in Coconut source)
    _coconut_is_data = True  #275 (line in Coconut source)
    __match_args__ = ('predicate',)  #275 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #275 (line in Coconut source)
    def __eq__(self, other):  #275 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #275 (line in Coconut source)
    def __hash__(self):  #275 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #275 (line in Coconut source)
    if not TYPE_CHECKING:  #275 (line in Coconut source)
        predicate: _coconut_typevar_P_5  #275 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #275 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #275 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #275 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #275 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #275 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #275 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (predicate,) = _coconut.data_field_getters(1)  #275 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #275 (line in Coconut source)

    @_coconut_tco  #280 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #280 (line in Coconut source)
        if reifyPredicate(self.predicate, x):  #281 (line in Coconut source)
            return _coconut_tail_call_of(Just)(RefineNotException(self))  #281 (line in Coconut source)
        return success  #281 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('predicate',))  #281 (line in Coconut source)

_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #284 (line in Coconut source)
if TYPE_CHECKING:  #284 (line in Coconut source)
    class _coconut_data_fields_And(_coconut.typing.Tuple['_coconut_typevar_L_0', '_coconut_typevar_R_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #284 (line in Coconut source)
        __match_args__ = ('left', 'right')  #284 (line in Coconut source)
        def __new__(cls, left: '_coconut_typevar_L_0', right: '_coconut_typevar_R_0'):  #284 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #284 (line in Coconut source)
        @_coconut.property  #284 (line in Coconut source)
        def left(self) -> '_coconut_typevar_L_0':  #284 (line in Coconut source)
            raise _coconut.NotImplementedError()  #284 (line in Coconut source)
        @_coconut.property  #284 (line in Coconut source)
        def right(self) -> '_coconut_typevar_R_0':  #284 (line in Coconut source)
            raise _coconut.NotImplementedError()  #284 (line in Coconut source)
else:  #284 (line in Coconut source)
    class _coconut_data_fields_And(_coconut.NamedTuple("And", [("left", '_coconut_typevar_L_0'), ("right", '_coconut_typevar_R_0')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #284 (line in Coconut source)
        __slots__ = ()  #284 (line in Coconut source)
class And(_coconut_data_fields_And[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #284 (line in Coconut source)
    """
    data And l r = And
    -- && in Haskell's types
    """  #288 (line in Coconut source)

    __slots__ = ()  #284 (line in Coconut source)
    _coconut_is_data = True  #284 (line in Coconut source)
    __match_args__ = ('left', 'right')  #284 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #284 (line in Coconut source)
    def __eq__(self, other):  #284 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #284 (line in Coconut source)
    def __hash__(self):  #284 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #284 (line in Coconut source)
        left: _coconut_typevar_L_0  #284 (line in Coconut source)
        right: _coconut_typevar_R_0  #284 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #284 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #284 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #284 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #284 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #284 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #284 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #284 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #284 (line in Coconut source)

    @_coconut_tco  #290 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #290 (line in Coconut source)
        _coconut_case_match_to_0 = (validate(self.left, x), validate(self.right, x))  #291 (line in Coconut source)
        if not TYPE_CHECKING:  #292 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_temp_30 = _coconut_sentinel  #292 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #292 (line in Coconut source)
        if not TYPE_CHECKING:  #292 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #292 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #292 (line in Coconut source)
            if TYPE_CHECKING:  #292 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #292 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #292 (line in Coconut source)
                _coconut_match_set_name_l = _coconut.unmatched  #292 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #292 (line in Coconut source)
                l = _coconut.unmatched  #292 (line in Coconut source)
                r = _coconut.unmatched  #292 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #292 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_case_match_to_0[0]  #292 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_case_match_to_0[1]  #292 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_31, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_32, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #292 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_32, Just, 'Just', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
                    if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_30 is not None):  #292 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_29[0]  #292 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_30[0]  #292 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #292 (line in Coconut source)
            if _coconut_case_match_check_0:  #292 (line in Coconut source)
                l = _coconut_match_set_name_l  #292 (line in Coconut source)
                r = _coconut_match_set_name_r  #292 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #292 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(l), Just(r))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #292 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #292 (line in Coconut source)
            return _coconut_tail_call_of(Just)(RefineAndException(self, These(l, r)))  #292 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #293 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #293 (line in Coconut source)
                if TYPE_CHECKING:  #293 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #293 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #293 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut.unmatched  #293 (line in Coconut source)
                    e = _coconut.unmatched  #293 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #293 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_case_match_to_0[0]  #293 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_29 is _coconut_match_temp_33 or _coconut.isinstance(_coconut_match_temp_33, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #293 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_29 is not _coconut_match_temp_33 else _coconut_match_temp_33  # type: _coconut_matched_fields  #293 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #293 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_34[0]  #293 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #293 (line in Coconut source)
                if _coconut_case_match_check_0:  #293 (line in Coconut source)
                    e = _coconut_match_set_name_e  #293 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #293 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(e), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #293 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #293 (line in Coconut source)
                return _coconut_tail_call_of(Just)(RefineAndException(self, This(e)))  #293 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #294 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #294 (line in Coconut source)
                if TYPE_CHECKING:  #294 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #294 (line in Coconut source)
                    assert not _coconut.isinstance(_coconut_case_match_to_0[0], _coconut.unhandled_data_type(Just, 1)[0] or Just)  #294 (line in Coconut source)
                    _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #294 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #294 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut.unmatched  #294 (line in Coconut source)
                    e = _coconut.unmatched  #294 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #294 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_case_match_to_0[1]  #294 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_30 is _coconut_match_temp_35 or _coconut.isinstance(_coconut_match_temp_35, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #294 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_30 is not _coconut_match_temp_35 else _coconut_match_temp_35  # type: _coconut_matched_fields  #294 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #294 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_36[0]  #294 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #294 (line in Coconut source)
                if _coconut_case_match_check_0:  #294 (line in Coconut source)
                    e = _coconut_match_set_name_e  #294 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #294 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Just(e))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #294 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #294 (line in Coconut source)
                return _coconut_tail_call_of(Just)(RefineAndException(self, That(e)))  #294 (line in Coconut source)
        return success  #295 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #295 (line in Coconut source)

_coconut_typevar_L_1 = _coconut.typing.TypeVar("_coconut_typevar_L_1", infer_variance=True)  #298 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #298 (line in Coconut source)
if TYPE_CHECKING:  #298 (line in Coconut source)
    class _coconut_data_fields_Or(_coconut.typing.Tuple['_coconut_typevar_L_1', '_coconut_typevar_R_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_1, _coconut_typevar_R_1]):  #298 (line in Coconut source)
        __match_args__ = ('left', 'right')  #298 (line in Coconut source)
        def __new__(cls, left: '_coconut_typevar_L_1', right: '_coconut_typevar_R_1'):  #298 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #298 (line in Coconut source)
        @_coconut.property  #298 (line in Coconut source)
        def left(self) -> '_coconut_typevar_L_1':  #298 (line in Coconut source)
            raise _coconut.NotImplementedError()  #298 (line in Coconut source)
        @_coconut.property  #298 (line in Coconut source)
        def right(self) -> '_coconut_typevar_R_1':  #298 (line in Coconut source)
            raise _coconut.NotImplementedError()  #298 (line in Coconut source)
else:  #298 (line in Coconut source)
    class _coconut_data_fields_Or(_coconut.NamedTuple("Or", [("left", '_coconut_typevar_L_1'), ("right", '_coconut_typevar_R_1')]), _coconut.typing.Generic[_coconut_typevar_L_1, _coconut_typevar_R_1]):  #298 (line in Coconut source)
        __slots__ = ()  #298 (line in Coconut source)
class Or(_coconut_data_fields_Or[_coconut_typevar_L_1, _coconut_typevar_R_1], _coconut.typing.Generic[_coconut_typevar_L_1, _coconut_typevar_R_1]):  #298 (line in Coconut source)
    """
    data Or l r = Or
    -- || in Haskell's types
    """  #302 (line in Coconut source)

    __slots__ = ()  #298 (line in Coconut source)
    _coconut_is_data = True  #298 (line in Coconut source)
    __match_args__ = ('left', 'right')  #298 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #298 (line in Coconut source)
    def __eq__(self, other):  #298 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #298 (line in Coconut source)
    def __hash__(self):  #298 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #298 (line in Coconut source)
    if not TYPE_CHECKING:  #298 (line in Coconut source)
        left: _coconut_typevar_L_1  #298 (line in Coconut source)
        right: _coconut_typevar_R_1  #298 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #298 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #298 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #298 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #298 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #298 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #298 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #298 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #298 (line in Coconut source)

    @_coconut_tco  #304 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #304 (line in Coconut source)
        _coconut_case_match_to_1 = (validate(self.left, x), validate(self.right, x))  #305 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #306 (line in Coconut source)
        if TYPE_CHECKING:  #306 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #306 (line in Coconut source)
            _coconut_match_set_name_l = _coconut.unmatched  #306 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #306 (line in Coconut source)
            l = _coconut.unmatched  #306 (line in Coconut source)
            r = _coconut.unmatched  #306 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #306 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_case_match_to_1[0]  #306 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_case_match_to_1[1]  #306 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_37, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_38, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #306 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, Just, 'Just', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, Just, 'Just', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #306 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_39[0]  #306 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_40[0]  #306 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #306 (line in Coconut source)
        if _coconut_case_match_check_1:  #306 (line in Coconut source)
            l = _coconut_match_set_name_l  #306 (line in Coconut source)
            r = _coconut_match_set_name_r  #306 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #306 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(l), Just(r))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #306 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #306 (line in Coconut source)
            return _coconut_tail_call_of(Just)(RefineOrException(self, l, r))  #306 (line in Coconut source)
        return success  #307 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #307 (line in Coconut source)

_coconut_typevar_L_2 = _coconut.typing.TypeVar("_coconut_typevar_L_2", infer_variance=True)  #310 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #310 (line in Coconut source)
if TYPE_CHECKING:  #310 (line in Coconut source)
    class _coconut_data_fields_Xor(_coconut.typing.Tuple['_coconut_typevar_L_2', '_coconut_typevar_R_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_2, _coconut_typevar_R_2]):  #310 (line in Coconut source)
        __match_args__ = ('left', 'right')  #310 (line in Coconut source)
        def __new__(cls, left: '_coconut_typevar_L_2', right: '_coconut_typevar_R_2'):  #310 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #310 (line in Coconut source)
        @_coconut.property  #310 (line in Coconut source)
        def left(self) -> '_coconut_typevar_L_2':  #310 (line in Coconut source)
            raise _coconut.NotImplementedError()  #310 (line in Coconut source)
        @_coconut.property  #310 (line in Coconut source)
        def right(self) -> '_coconut_typevar_R_2':  #310 (line in Coconut source)
            raise _coconut.NotImplementedError()  #310 (line in Coconut source)
else:  #310 (line in Coconut source)
    class _coconut_data_fields_Xor(_coconut.NamedTuple("Xor", [("left", '_coconut_typevar_L_2'), ("right", '_coconut_typevar_R_2')]), _coconut.typing.Generic[_coconut_typevar_L_2, _coconut_typevar_R_2]):  #310 (line in Coconut source)
        __slots__ = ()  #310 (line in Coconut source)
class Xor(_coconut_data_fields_Xor[_coconut_typevar_L_2, _coconut_typevar_R_2], _coconut.typing.Generic[_coconut_typevar_L_2, _coconut_typevar_R_2]):  #310 (line in Coconut source)
    """
    data Xor l r = Xor
    """  #313 (line in Coconut source)

    __slots__ = ()  #310 (line in Coconut source)
    _coconut_is_data = True  #310 (line in Coconut source)
    __match_args__ = ('left', 'right')  #310 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #310 (line in Coconut source)
    def __eq__(self, other):  #310 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #310 (line in Coconut source)
    def __hash__(self):  #310 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #310 (line in Coconut source)
    if not TYPE_CHECKING:  #310 (line in Coconut source)
        left: _coconut_typevar_L_2  #310 (line in Coconut source)
        right: _coconut_typevar_R_2  #310 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #310 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #310 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #310 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #310 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #310 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #310 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #310 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #310 (line in Coconut source)

    @_coconut_tco  #315 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #315 (line in Coconut source)
        _coconut_case_match_to_2 = (validate(self.left, x), validate(self.right, x))  #316 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #317 (line in Coconut source)
        if not TYPE_CHECKING:  #317 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)) else -1  #317 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #317 (line in Coconut source)
            if TYPE_CHECKING:  #317 (line in Coconut source)
                _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #317 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #317 (line in Coconut source)
                _coconut_match_set_name_l = _coconut.unmatched  #317 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #317 (line in Coconut source)
                l = _coconut.unmatched  #317 (line in Coconut source)
                r = _coconut.unmatched  #317 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #317 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_case_match_to_2[0]  #317 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_case_match_to_2[1]  #317 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_41, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_42, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #317 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, Just, 'Just', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, Just, 'Just', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                    if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_44 is not None):  #317 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_43[0]  #317 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_44[0]  #317 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #317 (line in Coconut source)
            if _coconut_case_match_check_2:  #317 (line in Coconut source)
                l = _coconut_match_set_name_l  #317 (line in Coconut source)
                r = _coconut_match_set_name_r  #317 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #317 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(l), Just(r))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #317 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #317 (line in Coconut source)
            return _coconut_tail_call_of(Just)(RefineXorException(self, Just((l, r))))  #317 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #318 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #318 (line in Coconut source)
                if TYPE_CHECKING:  #318 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #318 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #318 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #318 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_case_match_to_2[0]  #318 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_case_match_to_2[1]  #318 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_45, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))) and (_coconut.isinstance(_coconut_match_temp_46, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #318 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #318 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #318 (line in Coconut source)
                        if (_coconut_match_temp_47 is not None) and (_coconut_match_temp_48 is not None):  #318 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #318 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #318 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Nothing(), Nothing())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #318 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #318 (line in Coconut source)
                return _coconut_tail_call_of(Just)(RefineXorException(self, nothing))  #318 (line in Coconut source)
        return success  #319 (line in Coconut source)


    # Numbers:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #319 (line in Coconut source)

class LessThan(_coconut.NamedTuple("LessThan", [("n", '_coconut.typing.Union[int, float]')])):  #325 (line in Coconut source)
    """
    data LessThan n = LessThan
    """  #328 (line in Coconut source)

    __slots__ = ()  #325 (line in Coconut source)
    _coconut_is_data = True  #325 (line in Coconut source)
    __match_args__ = ('n',)  #325 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #325 (line in Coconut source)
    def __eq__(self, other):  #325 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #325 (line in Coconut source)
    def __hash__(self):  #325 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #325 (line in Coconut source)
    if not TYPE_CHECKING:  #325 (line in Coconut source)
        n: _coconut.typing.Union[int, float]  #325 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #325 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #325 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #325 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #325 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #325 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #325 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #325 (line in Coconut source)

    @_coconut_tco  #330 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #330 (line in Coconut source)
        return _coconut_tail_call_of(_check)(x < self.n, self, f"Value is not less than {self.n}")  #331 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #331 (line in Coconut source)

class GreaterThan(_coconut.NamedTuple("GreaterThan", [("n", '_coconut.typing.Union[int, float]')])):  #334 (line in Coconut source)
    """
    data GreaterThan n = GreaterThan
    """  #337 (line in Coconut source)

    __slots__ = ()  #334 (line in Coconut source)
    _coconut_is_data = True  #334 (line in Coconut source)
    __match_args__ = ('n',)  #334 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #334 (line in Coconut source)
    def __eq__(self, other):  #334 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #334 (line in Coconut source)
    def __hash__(self):  #334 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #334 (line in Coconut source)
    if not TYPE_CHECKING:  #334 (line in Coconut source)
        n: _coconut.typing.Union[int, float]  #334 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #334 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #334 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #334 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #334 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #334 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #334 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #334 (line in Coconut source)

    @_coconut_tco  #339 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #339 (line in Coconut source)
        return _coconut_tail_call_of(_check)(x > self.n, self, f"Value is not greater than {self.n}")  #340 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #340 (line in Coconut source)

class From(_coconut.NamedTuple("From", [("n", '_coconut.typing.Union[int, float]')])):  #343 (line in Coconut source)
    """
    data From n = From
    -- at least n
    """  #347 (line in Coconut source)

    __slots__ = ()  #343 (line in Coconut source)
    _coconut_is_data = True  #343 (line in Coconut source)
    __match_args__ = ('n',)  #343 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #343 (line in Coconut source)
    def __eq__(self, other):  #343 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #343 (line in Coconut source)
    def __hash__(self):  #343 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #343 (line in Coconut source)
    if not TYPE_CHECKING:  #343 (line in Coconut source)
        n: _coconut.typing.Union[int, float]  #343 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #343 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #343 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #343 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #343 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #343 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #343 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #343 (line in Coconut source)

    @_coconut_tco  #349 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #349 (line in Coconut source)
        return _coconut_tail_call_of(_check)(x >= self.n, self, f"Value is less than {self.n}")  #350 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #350 (line in Coconut source)

class To(_coconut.NamedTuple("To", [("n", '_coconut.typing.Union[int, float]')])):  #353 (line in Coconut source)
    """
    data To n = To
    -- at most n
    """  #357 (line in Coconut source)

    __slots__ = ()  #353 (line in Coconut source)
    _coconut_is_data = True  #353 (line in Coconut source)
    __match_args__ = ('n',)  #353 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #353 (line in Coconut source)
    def __eq__(self, other):  #353 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #353 (line in Coconut source)
    def __hash__(self):  #353 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #353 (line in Coconut source)
    if not TYPE_CHECKING:  #353 (line in Coconut source)
        n: _coconut.typing.Union[int, float]  #353 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #353 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #353 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #353 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #353 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #353 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #353 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #353 (line in Coconut source)

    @_coconut_tco  #359 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #359 (line in Coconut source)
        return _coconut_tail_call_of(_check)(x <= self.n, self, f"Value is greater than {self.n}")  #360 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #360 (line in Coconut source)

class FromTo(_coconut.NamedTuple("FromTo", [("low", '_coconut.typing.Union[int, float]'), ("high", '_coconut.typing.Union[int, float]')])):  #363 (line in Coconut source)
    """
    data FromTo mn mx = FromTo
    -- including both
    """  #367 (line in Coconut source)

    __slots__ = ()  #363 (line in Coconut source)
    _coconut_is_data = True  #363 (line in Coconut source)
    __match_args__ = ('low', 'high')  #363 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #363 (line in Coconut source)
    def __eq__(self, other):  #363 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #363 (line in Coconut source)
    def __hash__(self):  #363 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #363 (line in Coconut source)
    if not TYPE_CHECKING:  #363 (line in Coconut source)
        low: _coconut.typing.Union[int, float]  #363 (line in Coconut source)
        high: _coconut.typing.Union[int, float]  #363 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #363 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #363 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #363 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #363 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #363 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  #363 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #363 (line in Coconut source)

    @_coconut_tco  #369 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #369 (line in Coconut source)
        return _coconut_tail_call_of(_check)(  #370 (line in Coconut source)
            self.low <= x <= self.high,  #371 (line in Coconut source)
            self,  #372 (line in Coconut source)
            f"Value is out of range (minimum: {self.low}, maximum: {self.high})")  #373 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  #370 (line in Coconut source)

def NegativeFromTo(n: int, m: int) -> FromTo:  #377 (line in Coconut source)
    """
    data NegativeFromTo n m = NegativeFromTo
    -- from -n to m, since the numbers in Haskell's types can't be negative
    """  #381 (line in Coconut source)
    return FromTo(-n, m)  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(NegativeFromTo)  #377 (line in Coconut source)


class EqualTo(_coconut.NamedTuple("EqualTo", [("n", 'T.Any')])):  #385 (line in Coconut source)
    """
    data EqualTo n = EqualTo
    """  #388 (line in Coconut source)

    __slots__ = ()  #385 (line in Coconut source)
    _coconut_is_data = True  #385 (line in Coconut source)
    __match_args__ = ('n',)  #385 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #385 (line in Coconut source)
    def __eq__(self, other):  #385 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #385 (line in Coconut source)
    def __hash__(self):  #385 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #385 (line in Coconut source)
    if not TYPE_CHECKING:  #385 (line in Coconut source)
        n: T.Any  #385 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #385 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #385 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #385 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #385 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #385 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #385 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #385 (line in Coconut source)

    @_coconut_tco  #390 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #390 (line in Coconut source)
        return _coconut_tail_call_of(_check)(x == self.n, self, f"Value does not equal {self.n}")  #391 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #391 (line in Coconut source)

class NotEqualTo(_coconut.NamedTuple("NotEqualTo", [("n", 'T.Any')])):  #394 (line in Coconut source)
    """
    data NotEqualTo n = NotEqualTo
    """  #397 (line in Coconut source)

    __slots__ = ()  #394 (line in Coconut source)
    _coconut_is_data = True  #394 (line in Coconut source)
    __match_args__ = ('n',)  #394 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #394 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #394 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #394 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #394 (line in Coconut source)
    def __eq__(self, other):  #394 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #394 (line in Coconut source)
    def __hash__(self):  #394 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #394 (line in Coconut source)
    if not TYPE_CHECKING:  #394 (line in Coconut source)
        n: T.Any  #394 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #394 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #394 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #394 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #394 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #394 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #394 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #394 (line in Coconut source)

    @_coconut_tco  #399 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #399 (line in Coconut source)
        return _coconut_tail_call_of(_check)(x != self.n, self, f"Value does equal {self.n}")  #400 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #400 (line in Coconut source)

class DivisibleBy(_coconut.NamedTuple("DivisibleBy", [("n", 'int')])):  #403 (line in Coconut source)
    """
    data DivisibleBy n = DivisibleBy
    """  #406 (line in Coconut source)

    __slots__ = ()  #403 (line in Coconut source)
    _coconut_is_data = True  #403 (line in Coconut source)
    __match_args__ = ('n',)  #403 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #403 (line in Coconut source)
    def __eq__(self, other):  #403 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #403 (line in Coconut source)
    def __hash__(self):  #403 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #403 (line in Coconut source)
    if not TYPE_CHECKING:  #403 (line in Coconut source)
        n: int  #403 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #403 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #403 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #403 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #403 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #403 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #403 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #403 (line in Coconut source)

    @_coconut_tco  #408 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #408 (line in Coconut source)
        return _coconut_tail_call_of(_check)(x % self.n == 0, self, f"Value is not divisible by {self.n}")  #409 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #409 (line in Coconut source)

class Odd(_coconut.collections.namedtuple("Odd", ())):  #412 (line in Coconut source)
    """
    data Odd = Odd
    """  #415 (line in Coconut source)

    __slots__ = ()  #412 (line in Coconut source)
    _coconut_is_data = True  #412 (line in Coconut source)
    __match_args__ = ()  #412 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #412 (line in Coconut source)
    def __eq__(self, other):  #412 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #412 (line in Coconut source)
    def __hash__(self):  #412 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #412 (line in Coconut source)
    if not TYPE_CHECKING:  #412 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #412 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #412 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #412 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #412 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #412 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #412 (line in Coconut source)

    @_coconut_tco  #417 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #417 (line in Coconut source)
        return _coconut_tail_call_of(_check)(  #417 (line in Coconut source)
            odd(x), self, "Value is not odd.")  #418 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #417 (line in Coconut source)

class Even(_coconut.collections.namedtuple("Even", ())):  #422 (line in Coconut source)
    """
    data Even = Even
    """  #425 (line in Coconut source)

    __slots__ = ()  #422 (line in Coconut source)
    _coconut_is_data = True  #422 (line in Coconut source)
    __match_args__ = ()  #422 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #422 (line in Coconut source)
    def __eq__(self, other):  #422 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #422 (line in Coconut source)
    def __hash__(self):  #422 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #422 (line in Coconut source)
    if not TYPE_CHECKING:  #422 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #422 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #422 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #422 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #422 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #422 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #422 (line in Coconut source)

    @_coconut_tco  #427 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #427 (line in Coconut source)
        return _coconut_tail_call_of(_check)(  #427 (line in Coconut source)
            even(x), self, "Value is not even.")  #428 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #427 (line in Coconut source)

class NaN(_coconut.collections.namedtuple("NaN", ())):  #432 (line in Coconut source)
    """
    data NaN = NaN
    """  #435 (line in Coconut source)

    __slots__ = ()  #432 (line in Coconut source)
    _coconut_is_data = True  #432 (line in Coconut source)
    __match_args__ = ()  #432 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #432 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #432 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #432 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #432 (line in Coconut source)
    def __eq__(self, other):  #432 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #432 (line in Coconut source)
    def __hash__(self):  #432 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #432 (line in Coconut source)
    if not TYPE_CHECKING:  #432 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #432 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #432 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #432 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #432 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #432 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #432 (line in Coconut source)

    @_coconut_tco  #437 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #437 (line in Coconut source)
        return _coconut_tail_call_of(_check)(_math.isnan(x), self, "Value is not IEEE \"not-a-number\" (NaN).")  #438 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #438 (line in Coconut source)

class Infinite(_coconut.collections.namedtuple("Infinite", ())):  #441 (line in Coconut source)
    """
    data Infinite = Infinite
    """  #444 (line in Coconut source)

    __slots__ = ()  #441 (line in Coconut source)
    _coconut_is_data = True  #441 (line in Coconut source)
    __match_args__ = ()  #441 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #441 (line in Coconut source)
    def __eq__(self, other):  #441 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #441 (line in Coconut source)
    def __hash__(self):  #441 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #441 (line in Coconut source)
    if not TYPE_CHECKING:  #441 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #441 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #441 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #441 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #441 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #441 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #441 (line in Coconut source)

    @_coconut_tco  #446 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #446 (line in Coconut source)
        return _coconut_tail_call_of(_check)(_math.isinf(x), self, "Value is not IEEE infinity or negative infinity.")  #447 (line in Coconut source)


    #: type Positive = GreaterThan 0

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #447 (line in Coconut source)

Positive: GreaterThan = GreaterThan(0)  #451 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #451 (line in Coconut source)

#: type NonPositive = To 0
NonPositive: To = To(0)  #454 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #454 (line in Coconut source)

#: type Negative = LessThan 0
Negative: LessThan = LessThan(0)  #457 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #457 (line in Coconut source)

#: type NonNegative = From 0
NonNegative: From = From(0)  #460 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #460 (line in Coconut source)

#: type ZeroToOne = FromTo 0 1
ZeroToOne: FromTo = FromTo(0, 1)  #463 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #463 (line in Coconut source)

#: type NonZero = NotEqualTo 0
NonZero: NotEqualTo = NotEqualTo(0)  #466 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #466 (line in Coconut source)


# Containers:


@_coconut_tco  #472 (line in Coconut source)
def _sized(  #472 (line in Coconut source)
    predicate: T.Any,  #473 (line in Coconut source)
    x: T.Any,  #474 (line in Coconut source)
    holds: _coconut.typing.Callable[[int, int], bool],  #475 (line in Coconut source)
    description: str  #476 (line in Coconut source)
    ) -> Maybe[RefineException]:  #477 (line in Coconut source)
    size = length(x)  #478 (line in Coconut source)
    kind = (  #479 (line in Coconut source)
        "Text"  #480 (line in Coconut source)
        if (_coconut.isinstance)(x, str)  #481 (line in Coconut source)
        else "ByteString"  #482 (line in Coconut source)
        if (_coconut.isinstance)(x, bytes)  #483 (line in Coconut source)
        else "Foldable")  #484 (line in Coconut source)
    return _coconut_tail_call_of(_check)(  #486 (line in Coconut source)
        holds(size, predicate.n),  #487 (line in Coconut source)
        predicate,  #488 (line in Coconut source)
        f"Size of {kind} is not {description} {predicate.n}. Size is: {size}")  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sized)  #472 (line in Coconut source)


class SizeLessThan(_coconut.NamedTuple("SizeLessThan", [("n", 'int')])):  #493 (line in Coconut source)
    """
    data SizeLessThan n = SizeLessThan
    """  #496 (line in Coconut source)

    __slots__ = ()  #493 (line in Coconut source)
    _coconut_is_data = True  #493 (line in Coconut source)
    __match_args__ = ('n',)  #493 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #493 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #493 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #493 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #493 (line in Coconut source)
    def __eq__(self, other):  #493 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #493 (line in Coconut source)
    def __hash__(self):  #493 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #493 (line in Coconut source)
    if not TYPE_CHECKING:  #493 (line in Coconut source)
        n: int  #493 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #493 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #493 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #493 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #493 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #493 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #493 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #493 (line in Coconut source)

    @_coconut_tco  #498 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #498 (line in Coconut source)
        return _coconut_tail_call_of(_sized)(  #498 (line in Coconut source)
            self, x, (_coconut.operator.lt), "less than")  #499 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #498 (line in Coconut source)

class SizeGreaterThan(_coconut.NamedTuple("SizeGreaterThan", [("n", 'int')])):  #503 (line in Coconut source)
    """
    data SizeGreaterThan n = SizeGreaterThan
    """  #506 (line in Coconut source)

    __slots__ = ()  #503 (line in Coconut source)
    _coconut_is_data = True  #503 (line in Coconut source)
    __match_args__ = ('n',)  #503 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #503 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #503 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #503 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #503 (line in Coconut source)
    def __eq__(self, other):  #503 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #503 (line in Coconut source)
    def __hash__(self):  #503 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #503 (line in Coconut source)
    if not TYPE_CHECKING:  #503 (line in Coconut source)
        n: int  #503 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #503 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #503 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #503 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #503 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #503 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #503 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #503 (line in Coconut source)

    @_coconut_tco  #508 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #508 (line in Coconut source)
        return _coconut_tail_call_of(_sized)(  #508 (line in Coconut source)
            self, x, (_coconut.operator.gt), "greater than")  #509 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #508 (line in Coconut source)

class SizeEqualTo(_coconut.NamedTuple("SizeEqualTo", [("n", 'int')])):  #513 (line in Coconut source)
    """
    data SizeEqualTo n = SizeEqualTo
    """  #516 (line in Coconut source)

    __slots__ = ()  #513 (line in Coconut source)
    _coconut_is_data = True  #513 (line in Coconut source)
    __match_args__ = ('n',)  #513 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #513 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #513 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #513 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #513 (line in Coconut source)
    def __eq__(self, other):  #513 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #513 (line in Coconut source)
    def __hash__(self):  #513 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #513 (line in Coconut source)
    if not TYPE_CHECKING:  #513 (line in Coconut source)
        n: int  #513 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #513 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #513 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #513 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #513 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #513 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #513 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #513 (line in Coconut source)

    @_coconut_tco  #518 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #518 (line in Coconut source)
        return _coconut_tail_call_of(_sized)(  #518 (line in Coconut source)
            self, x, (_coconut.operator.eq), "equal to")  #519 (line in Coconut source)


    #: type Empty = SizeEqualTo 0

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #518 (line in Coconut source)

Empty: SizeEqualTo = SizeEqualTo(0)  #524 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #524 (line in Coconut source)

#: type NonEmpty = SizeGreaterThan 0
NonEmpty: SizeGreaterThan = SizeGreaterThan(0)  #527 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #527 (line in Coconut source)


def _ordered(leq: _coconut.typing.Callable[[T.Any], bool], x: T.Any) -> bool:  #530 (line in Coconut source)
    """Whether leq is true of each pair of neighbors in x."""  #531 (line in Coconut source)
    return (  #532 (line in Coconut source)
        (all)(  #535 (line in Coconut source)
        (map)(leq,  #534 (line in Coconut source)
        windowsof(2, toList(x)))))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordered)  #530 (line in Coconut source)


class Ascending(_coconut.collections.namedtuple("Ascending", ())):  #539 (line in Coconut source)
    """
    data Ascending = Ascending
    -- each at least the one before it
    """  #543 (line in Coconut source)

    __slots__ = ()  #539 (line in Coconut source)
    _coconut_is_data = True  #539 (line in Coconut source)
    __match_args__ = ()  #539 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #539 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #539 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #539 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #539 (line in Coconut source)
    def __eq__(self, other):  #539 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #539 (line in Coconut source)
    def __hash__(self):  #539 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #539 (line in Coconut source)
    if not TYPE_CHECKING:  #539 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #539 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #539 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #539 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #539 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #539 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #539 (line in Coconut source)

    @_coconut_tco  #545 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #545 (line in Coconut source)
        return _coconut_tail_call_of(_check)(  #546 (line in Coconut source)
            _ordered(lambda p: p[0] <= p[1], x), self, "Foldable is not in ascending order.")  #547 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #546 (line in Coconut source)

class Descending(_coconut.collections.namedtuple("Descending", ())):  #551 (line in Coconut source)
    """
    data Descending = Descending
    """  #554 (line in Coconut source)

    __slots__ = ()  #551 (line in Coconut source)
    _coconut_is_data = True  #551 (line in Coconut source)
    __match_args__ = ()  #551 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #551 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #551 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #551 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #551 (line in Coconut source)
    def __eq__(self, other):  #551 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #551 (line in Coconut source)
    def __hash__(self):  #551 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #551 (line in Coconut source)
    if not TYPE_CHECKING:  #551 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #551 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #551 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #551 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #551 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #551 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #551 (line in Coconut source)

    @_coconut_tco  #556 (line in Coconut source)
    def __validate__(self, x: T.Any) -> Maybe[RefineException]:  #556 (line in Coconut source)
        return _coconut_tail_call_of(_check)(  #557 (line in Coconut source)
            _ordered(lambda p: p[0] >= p[1], x), self, "Foldable is not in descending order.")  #558 (line in Coconut source)


    # Weakening:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #557 (line in Coconut source)

if TYPE_CHECKING:  #565 (line in Coconut source)
    def _implies(p: T.Any, q: T.Any) -> bool:  #565 (line in Coconut source)
        """Whether everything that the first predicate holds for, the second does too."""  #565 (line in Coconut source)

        _coconut_case_p_0 = p  #568 (line in Coconut source)
        _coconut_case_q_0 = q  #568 (line in Coconut source)
        if _coconut_case_p_0 == _coconut_case_q_0:  #568 (line in Coconut source)
            return True  #568 (line in Coconut source)
        _coconut_case_item_0 = p  #569 (line in Coconut source)
        _coconut_case_item_1 = q  #569 (line in Coconut source)
        if _coconut.bool():  #569 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, LessThan)  #569 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, LessThan)  #569 (line in Coconut source)
            _coconut_case_n_0 = _coconut_case_item_0.n  #569 (line in Coconut source)
            _coconut_case_m_0 = _coconut_case_item_1.n  #569 (line in Coconut source)
            return _coconut_case_n_0 <= _coconut_case_m_0  #569 (line in Coconut source)
        _coconut_case_item_2 = p  #570 (line in Coconut source)
        _coconut_case_item_3 = q  #570 (line in Coconut source)
        if _coconut.bool():  #570 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, LessThan)  #570 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, To)  #570 (line in Coconut source)
            _coconut_case_n_1 = _coconut_case_item_2.n  #570 (line in Coconut source)
            _coconut_case_m_1 = _coconut_case_item_3.n  #570 (line in Coconut source)
            return _coconut_case_n_1 <= _coconut_case_m_1  #570 (line in Coconut source)
        _coconut_case_item_4 = p  #571 (line in Coconut source)
        _coconut_case_item_5 = q  #571 (line in Coconut source)
        if _coconut.bool():  #571 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, To)  #571 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, To)  #571 (line in Coconut source)
            _coconut_case_n_2 = _coconut_case_item_4.n  #571 (line in Coconut source)
            _coconut_case_m_2 = _coconut_case_item_5.n  #571 (line in Coconut source)
            return _coconut_case_n_2 <= _coconut_case_m_2  #571 (line in Coconut source)
        _coconut_case_item_6 = p  #572 (line in Coconut source)
        _coconut_case_item_7 = q  #572 (line in Coconut source)
        if _coconut.bool():  #572 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, GreaterThan)  #572 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, GreaterThan)  #572 (line in Coconut source)
            _coconut_case_n_3 = _coconut_case_item_6.n  #572 (line in Coconut source)
            _coconut_case_m_3 = _coconut_case_item_7.n  #572 (line in Coconut source)
            return _coconut_case_m_3 <= _coconut_case_n_3  #572 (line in Coconut source)
        _coconut_case_item_8 = p  #573 (line in Coconut source)
        _coconut_case_item_9 = q  #573 (line in Coconut source)
        if _coconut.bool():  #573 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, GreaterThan)  #573 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, From)  #573 (line in Coconut source)
            _coconut_case_n_4 = _coconut_case_item_8.n  #573 (line in Coconut source)
            _coconut_case_m_4 = _coconut_case_item_9.n  #573 (line in Coconut source)
            return _coconut_case_m_4 <= _coconut_case_n_4  #573 (line in Coconut source)
        _coconut_case_item_10 = p  #574 (line in Coconut source)
        _coconut_case_item_11 = q  #574 (line in Coconut source)
        if _coconut.bool():  #574 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, From)  #574 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, From)  #574 (line in Coconut source)
            _coconut_case_n_5 = _coconut_case_item_10.n  #574 (line in Coconut source)
            _coconut_case_m_5 = _coconut_case_item_11.n  #574 (line in Coconut source)
            return _coconut_case_m_5 <= _coconut_case_n_5  #574 (line in Coconut source)
        _coconut_case_item_12 = p  #575 (line in Coconut source)
        _coconut_case_item_13 = q  #575 (line in Coconut source)
        if _coconut.bool():  #575 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, FromTo)  #575 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, FromTo)  #575 (line in Coconut source)
            _coconut_case_n_6 = _coconut_case_item_12.low  #575 (line in Coconut source)
            _coconut_case_m_6 = _coconut_case_item_12.high  #575 (line in Coconut source)
            _coconut_case_p_1 = _coconut_case_item_13.low  #575 (line in Coconut source)
            _coconut_case_q_1 = _coconut_case_item_13.high  #575 (line in Coconut source)
            return _coconut_case_p_1 <= _coconut_case_n_6 and _coconut_case_m_6 <= _coconut_case_q_1  #575 (line in Coconut source)
        _coconut_case_item_14 = p  #576 (line in Coconut source)
        _coconut_case_item_15 = q  #576 (line in Coconut source)
        if _coconut.bool():  #576 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, FromTo)  #576 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, From)  #576 (line in Coconut source)
            _coconut_case_n_7 = _coconut_case_item_14.low  #576 (line in Coconut source)
            _coconut_case_p_2 = _coconut_case_item_15.n  #576 (line in Coconut source)
            return _coconut_case_p_2 <= _coconut_case_n_7  #576 (line in Coconut source)
        _coconut_case_item_16 = p  #577 (line in Coconut source)
        _coconut_case_item_17 = q  #577 (line in Coconut source)
        if _coconut.bool():  #577 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, FromTo)  #577 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, To)  #577 (line in Coconut source)
            _coconut_case_m_7 = _coconut_case_item_16.high  #577 (line in Coconut source)
            _coconut_case_q_2 = _coconut_case_item_17.n  #577 (line in Coconut source)
            return _coconut_case_m_7 <= _coconut_case_q_2  #577 (line in Coconut source)
        _coconut_case_item_18 = p  #578 (line in Coconut source)
        _coconut_case_item_19 = q  #578 (line in Coconut source)
        if _coconut.bool():  #578 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_18, SizeLessThan)  #578 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, SizeLessThan)  #578 (line in Coconut source)
            _coconut_case_n_8 = _coconut_case_item_18.n  #578 (line in Coconut source)
            _coconut_case_m_8 = _coconut_case_item_19.n  #578 (line in Coconut source)
            return _coconut_case_n_8 <= _coconut_case_m_8  #578 (line in Coconut source)
        _coconut_case_item_20 = p  #579 (line in Coconut source)
        _coconut_case_item_21 = q  #579 (line in Coconut source)
        if _coconut.bool():  #579 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, SizeGreaterThan)  #579 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, SizeGreaterThan)  #579 (line in Coconut source)
            _coconut_case_n_9 = _coconut_case_item_20.n  #579 (line in Coconut source)
            _coconut_case_m_9 = _coconut_case_item_21.n  #579 (line in Coconut source)
            return _coconut_case_m_9 <= _coconut_case_n_9  #579 (line in Coconut source)
        return False  #580 (line in Coconut source)


else:  #565 (line in Coconut source)
    @_coconut_match_params('0 p, q', {"p": 'T.Any', "q": 'T.Any', "return": 'bool'})  #565 (line in Coconut source)
    def _implies(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #565 (line in Coconut source)
        """Whether everything that the first predicate holds for, the second does too."""  #565 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #565 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #565 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #565 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #565 (line in Coconut source)
        if not _coconut_match_check_3:  #568 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #568 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #568 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #568 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #568 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_49  #568 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_50  #568 (line in Coconut source)
                if not _coconut_match_kwargs:  #568 (line in Coconut source)
                    _coconut_match_check_3 = True  #568 (line in Coconut source)
            if _coconut_match_check_3:  #568 (line in Coconut source)
                p = _coconut_match_set_name_p  #568 (line in Coconut source)
                q = _coconut_match_set_name_q  #568 (line in Coconut source)
                if p == q:  #568 (line in Coconut source)

                    return True  #568 (line in Coconut source)
                else:  #568 (line in Coconut source)
                    _coconut_match_check_3 = False  #568 (line in Coconut source)

        if not _coconut_match_check_3:  #569 (line in Coconut source)
            if not TYPE_CHECKING:  #569 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], LessThan)) if _coconut_match_args_len == 2 else False  #569 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #569 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #569 (line in Coconut source)
                if _coconut_match_args_len == 2:  #569 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[0]  #569 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1]  #569 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_51, LessThan))) and (_coconut.isinstance(_coconut_match_temp_52, LessThan)):  #569 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is LessThan and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, LessThan, 'LessThan', 1)  #569 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is LessThan and _coconut.len(_coconut_match_temp_52) == 1 else _coconut_match_data_fields(_coconut_match_temp_52, LessThan, 'LessThan', 1)  #569 (line in Coconut source)
                        if (_coconut_match_temp_53 is not None) and (_coconut_match_temp_54 is not None):  #569 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_53[0]  #569 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_54[0]  #569 (line in Coconut source)
                            if not _coconut_match_kwargs:  #569 (line in Coconut source)
                                _coconut_match_check_3 = True  #569 (line in Coconut source)
                if _coconut_match_check_3:  #569 (line in Coconut source)
                    n = _coconut_match_set_name_n  #569 (line in Coconut source)
                    m = _coconut_match_set_name_m  #569 (line in Coconut source)

                    return n <= m  #569 (line in Coconut source)

        if not _coconut_match_check_3:  #570 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #570 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #570 (line in Coconut source)
                if _coconut_match_args_len == 2:  #570 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0]  #570 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1]  #570 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_55, LessThan))) and (_coconut.isinstance(_coconut_match_temp_56, To)):  #570 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is LessThan and _coconut.len(_coconut_match_temp_55) == 1 else _coconut_match_data_fields(_coconut_match_temp_55, LessThan, 'LessThan', 1)  #570 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is To and _coconut.len(_coconut_match_temp_56) == 1 else _coconut_match_data_fields(_coconut_match_temp_56, To, 'To', 1)  #570 (line in Coconut source)
                        if (_coconut_match_temp_57 is not None) and (_coconut_match_temp_58 is not None):  #570 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_57[0]  #570 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_58[0]  #570 (line in Coconut source)
                            if not _coconut_match_kwargs:  #570 (line in Coconut source)
                                _coconut_match_check_3 = True  #570 (line in Coconut source)
                if _coconut_match_check_3:  #570 (line in Coconut source)
                    n = _coconut_match_set_name_n  #570 (line in Coconut source)
                    m = _coconut_match_set_name_m  #570 (line in Coconut source)

                    return n <= m  #570 (line in Coconut source)

        if not _coconut_match_check_3:  #571 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #571 (line in Coconut source)
            if _coconut_match_args_len == 2:  #571 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #571 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1]  #571 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_59, To)) and (_coconut.isinstance(_coconut_match_temp_60, To)):  #571 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is To and _coconut.len(_coconut_match_temp_59) == 1 else _coconut_match_data_fields(_coconut_match_temp_59, To, 'To', 1)  #571 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is To and _coconut.len(_coconut_match_temp_60) == 1 else _coconut_match_data_fields(_coconut_match_temp_60, To, 'To', 1)  #571 (line in Coconut source)
                    if (_coconut_match_temp_61 is not None) and (_coconut_match_temp_62 is not None):  #571 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_61[0]  #571 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_62[0]  #571 (line in Coconut source)
                        if not _coconut_match_kwargs:  #571 (line in Coconut source)
                            _coconut_match_check_3 = True  #571 (line in Coconut source)
            if _coconut_match_check_3:  #571 (line in Coconut source)
                n = _coconut_match_set_name_n  #571 (line in Coconut source)
                m = _coconut_match_set_name_m  #571 (line in Coconut source)

                return n <= m  #571 (line in Coconut source)

        if not _coconut_match_check_3:  #572 (line in Coconut source)
            if not TYPE_CHECKING:  #572 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut.isinstance(_coconut_match_args[0], GreaterThan)) if _coconut_match_args_len == 2 else False  #572 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #572 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #572 (line in Coconut source)
                if _coconut_match_args_len == 2:  #572 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0]  #572 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[1]  #572 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_63, GreaterThan))) and (_coconut.isinstance(_coconut_match_temp_64, GreaterThan)):  #572 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is GreaterThan and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, GreaterThan, 'GreaterThan', 1)  #572 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is GreaterThan and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, GreaterThan, 'GreaterThan', 1)  #572 (line in Coconut source)
                        if (_coconut_match_temp_65 is not None) and (_coconut_match_temp_66 is not None):  #572 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_65[0]  #572 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_66[0]  #572 (line in Coconut source)
                            if not _coconut_match_kwargs:  #572 (line in Coconut source)
                                _coconut_match_check_3 = True  #572 (line in Coconut source)
                if _coconut_match_check_3:  #572 (line in Coconut source)
                    n = _coconut_match_set_name_n  #572 (line in Coconut source)
                    m = _coconut_match_set_name_m  #572 (line in Coconut source)

                    return m <= n  #572 (line in Coconut source)

        if not _coconut_match_check_3:  #573 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #573 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #573 (line in Coconut source)
                if _coconut_match_args_len == 2:  #573 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #573 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[1]  #573 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_67, GreaterThan))) and (_coconut.isinstance(_coconut_match_temp_68, From)):  #573 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is GreaterThan and _coconut.len(_coconut_match_temp_67) == 1 else _coconut_match_data_fields(_coconut_match_temp_67, GreaterThan, 'GreaterThan', 1)  #573 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is From and _coconut.len(_coconut_match_temp_68) == 1 else _coconut_match_data_fields(_coconut_match_temp_68, From, 'From', 1)  #573 (line in Coconut source)
                        if (_coconut_match_temp_69 is not None) and (_coconut_match_temp_70 is not None):  #573 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_69[0]  #573 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_70[0]  #573 (line in Coconut source)
                            if not _coconut_match_kwargs:  #573 (line in Coconut source)
                                _coconut_match_check_3 = True  #573 (line in Coconut source)
                if _coconut_match_check_3:  #573 (line in Coconut source)
                    n = _coconut_match_set_name_n  #573 (line in Coconut source)
                    m = _coconut_match_set_name_m  #573 (line in Coconut source)

                    return m <= n  #573 (line in Coconut source)

        if not _coconut_match_check_3:  #574 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #574 (line in Coconut source)
            if _coconut_match_args_len == 2:  #574 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0]  #574 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1]  #574 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_71, From)) and (_coconut.isinstance(_coconut_match_temp_72, From)):  #574 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is From and _coconut.len(_coconut_match_temp_71) == 1 else _coconut_match_data_fields(_coconut_match_temp_71, From, 'From', 1)  #574 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_temp_72 if _coconut_type(_coconut_match_temp_72) is From and _coconut.len(_coconut_match_temp_72) == 1 else _coconut_match_data_fields(_coconut_match_temp_72, From, 'From', 1)  #574 (line in Coconut source)
                    if (_coconut_match_temp_73 is not None) and (_coconut_match_temp_74 is not None):  #574 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_73[0]  #574 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_74[0]  #574 (line in Coconut source)
                        if not _coconut_match_kwargs:  #574 (line in Coconut source)
                            _coconut_match_check_3 = True  #574 (line in Coconut source)
            if _coconut_match_check_3:  #574 (line in Coconut source)
                n = _coconut_match_set_name_n  #574 (line in Coconut source)
                m = _coconut_match_set_name_m  #574 (line in Coconut source)

                return m <= n  #574 (line in Coconut source)

        if not _coconut_match_check_3:  #575 (line in Coconut source)
            if not TYPE_CHECKING:  #575 (line in Coconut source)
                _coconut_case_fact_4 = (_coconut.isinstance(_coconut_match_args[0], FromTo)) if _coconut_match_args_len == 2 else False  #575 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4:  #575 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #575 (line in Coconut source)
                if _coconut_match_args_len == 2:  #575 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[0]  #575 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[1]  #575 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_75, FromTo))) and (_coconut.isinstance(_coconut_match_temp_76, FromTo)):  #575 (line in Coconut source)
                        _coconut_match_temp_77 = _coconut_match_temp_75 if _coconut_type(_coconut_match_temp_75) is FromTo and _coconut.len(_coconut_match_temp_75) == 2 else _coconut_match_data_fields(_coconut_match_temp_75, FromTo, 'FromTo', 2)  #575 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is FromTo and _coconut.len(_coconut_match_temp_76) == 2 else _coconut_match_data_fields(_coconut_match_temp_76, FromTo, 'FromTo', 2)  #575 (line in Coconut source)
                        if (_coconut_match_temp_77 is not None) and (_coconut_match_temp_78 is not None):  #575 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_77[0]  #575 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_77[1]  #575 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_78[0]  #575 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_78[1]  #575 (line in Coconut source)
                            if not _coconut_match_kwargs:  #575 (line in Coconut source)
                                _coconut_match_check_3 = True  #575 (line in Coconut source)
                if _coconut_match_check_3:  #575 (line in Coconut source)
                    n = _coconut_match_set_name_n  #575 (line in Coconut source)
                    m = _coconut_match_set_name_m  #575 (line in Coconut source)
                    p = _coconut_match_set_name_p  #575 (line in Coconut source)
                    q = _coconut_match_set_name_q  #575 (line in Coconut source)

                    return p <= n and m <= q  #575 (line in Coconut source)

        if not _coconut_match_check_3:  #576 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4:  #576 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #576 (line in Coconut source)
                if _coconut_match_args_len == 2:  #576 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[0]  #576 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_args[1]  #576 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_79, FromTo))) and (_coconut.isinstance(_coconut_match_temp_80, From)):  #576 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is FromTo and _coconut.len(_coconut_match_temp_79) == 2 else _coconut_match_data_fields(_coconut_match_temp_79, FromTo, 'FromTo', 2)  #576 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_temp_80 if _coconut_type(_coconut_match_temp_80) is From and _coconut.len(_coconut_match_temp_80) == 1 else _coconut_match_data_fields(_coconut_match_temp_80, From, 'From', 1)  #576 (line in Coconut source)
                        if (_coconut_match_temp_81 is not None) and (_coconut_match_temp_82 is not None):  #576 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_81[0]  #576 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_82[0]  #576 (line in Coconut source)
                            if not _coconut_match_kwargs:  #576 (line in Coconut source)
                                _coconut_match_check_3 = True  #576 (line in Coconut source)
                if _coconut_match_check_3:  #576 (line in Coconut source)
                    n = _coconut_match_set_name_n  #576 (line in Coconut source)
                    p = _coconut_match_set_name_p  #576 (line in Coconut source)

                    return p <= n  #576 (line in Coconut source)

        if not _coconut_match_check_3:  #577 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4:  #577 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #577 (line in Coconut source)
                if _coconut_match_args_len == 2:  #577 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[0]  #577 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[1]  #577 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_83, FromTo))) and (_coconut.isinstance(_coconut_match_temp_84, To)):  #577 (line in Coconut source)
                        _coconut_match_temp_85 = _coconut_match_temp_83 if _coconut_type(_coconut_match_temp_83) is FromTo and _coconut.len(_coconut_match_temp_83) == 2 else _coconut_match_data_fields(_coconut_match_temp_83, FromTo, 'FromTo', 2)  #577 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_match_temp_84 if _coconut_type(_coconut_match_temp_84) is To and _coconut.len(_coconut_match_temp_84) == 1 else _coconut_match_data_fields(_coconut_match_temp_84, To, 'To', 1)  #577 (line in Coconut source)
                        if (_coconut_match_temp_85 is not None) and (_coconut_match_temp_86 is not None):  #577 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_85[1]  #577 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_86[0]  #577 (line in Coconut source)
                            if not _coconut_match_kwargs:  #577 (line in Coconut source)
                                _coconut_match_check_3 = True  #577 (line in Coconut source)
                if _coconut_match_check_3:  #577 (line in Coconut source)
                    m = _coconut_match_set_name_m  #577 (line in Coconut source)
                    q = _coconut_match_set_name_q  #577 (line in Coconut source)

                    return m <= q  #577 (line in Coconut source)

        if not _coconut_match_check_3:  #578 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #578 (line in Coconut source)
            if _coconut_match_args_len == 2:  #578 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0]  #578 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1]  #578 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_87, SizeLessThan)) and (_coconut.isinstance(_coconut_match_temp_88, SizeLessThan)):  #578 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_temp_87 if _coconut_type(_coconut_match_temp_87) is SizeLessThan and _coconut.len(_coconut_match_temp_87) == 1 else _coconut_match_data_fields(_coconut_match_temp_87, SizeLessThan, 'SizeLessThan', 1)  #578 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is SizeLessThan and _coconut.len(_coconut_match_temp_88) == 1 else _coconut_match_data_fields(_coconut_match_temp_88, SizeLessThan, 'SizeLessThan', 1)  #578 (line in Coconut source)
                    if (_coconut_match_temp_89 is not None) and (_coconut_match_temp_90 is not None):  #578 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_89[0]  #578 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_90[0]  #578 (line in Coconut source)
                        if not _coconut_match_kwargs:  #578 (line in Coconut source)
                            _coconut_match_check_3 = True  #578 (line in Coconut source)
            if _coconut_match_check_3:  #578 (line in Coconut source)
                n = _coconut_match_set_name_n  #578 (line in Coconut source)
                m = _coconut_match_set_name_m  #578 (line in Coconut source)

                return n <= m  #578 (line in Coconut source)

        if not _coconut_match_check_3:  #579 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #579 (line in Coconut source)
            if _coconut_match_args_len == 2:  #579 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0]  #579 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1]  #579 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_91, SizeGreaterThan)) and (_coconut.isinstance(_coconut_match_temp_92, SizeGreaterThan)):  #579 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_temp_91 if _coconut_type(_coconut_match_temp_91) is SizeGreaterThan and _coconut.len(_coconut_match_temp_91) == 1 else _coconut_match_data_fields(_coconut_match_temp_91, SizeGreaterThan, 'SizeGreaterThan', 1)  #579 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_temp_92 if _coconut_type(_coconut_match_temp_92) is SizeGreaterThan and _coconut.len(_coconut_match_temp_92) == 1 else _coconut_match_data_fields(_coconut_match_temp_92, SizeGreaterThan, 'SizeGreaterThan', 1)  #579 (line in Coconut source)
                    if (_coconut_match_temp_93 is not None) and (_coconut_match_temp_94 is not None):  #579 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_93[0]  #579 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_94[0]  #579 (line in Coconut source)
                        if not _coconut_match_kwargs:  #579 (line in Coconut source)
                            _coconut_match_check_3 = True  #579 (line in Coconut source)
            if _coconut_match_check_3:  #579 (line in Coconut source)
                n = _coconut_match_set_name_n  #579 (line in Coconut source)
                m = _coconut_match_set_name_m  #579 (line in Coconut source)

                return m <= n  #579 (line in Coconut source)

        if not _coconut_match_check_3:  #580 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #580 (line in Coconut source)
            if _coconut_match_args_len == 2:  #580 (line in Coconut source)
                if not _coconut_match_kwargs:  #580 (line in Coconut source)
                    _coconut_match_check_3 = True  #580 (line in Coconut source)
            if _coconut_match_check_3:  #580 (line in Coconut source)

                return False  #580 (line in Coconut source)



        if _coconut_match_check_3 is False:  #565 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _implies', _coconut_match_args, _coconut_match_kwargs)  #565 (line in Coconut source)




_coconut_typevar_P_6 = _coconut.typing.TypeVar("_coconut_typevar_P_6", infer_variance=True)  #583 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #583 (line in Coconut source)

def weaken(predicate: _coconut_typevar_P_6, r: Refined[T.Any, _coconut_typevar_A_8]) -> Refined[_coconut_typevar_P_6, _coconut_typevar_A_8]:  #583 (line in Coconut source)
    """
    weaken :: Weaken from to => Refined from x -> Refined to x
    -- without checking the value, if what's known of it is enough: from
    --  LessThan(5) to LessThan(10). It's a TypeError if it isn't.
    """  #588 (line in Coconut source)
    if not _implies(r.predicate, predicate):  #589 (line in Coconut source)
        raise TypeError(f"weaken: {show(r.predicate)} doesn't imply {show(predicate)}")  #590 (line in Coconut source)
    return Refined(predicate, r.value)  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weaken)  #583 (line in Coconut source)


_coconut_typevar_P_7 = _coconut.typing.TypeVar("_coconut_typevar_P_7", infer_variance=True)  #594 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #594 (line in Coconut source)

def andLeft(r: Refined[And[_coconut_typevar_P_7, T.Any], _coconut_typevar_A_9]) -> Refined[_coconut_typevar_P_7, _coconut_typevar_A_9]:  #594 (line in Coconut source)
    """
    andLeft :: Refined (And l r) x -> Refined l x
    """  #597 (line in Coconut source)
    return Refined(r.predicate.left, r.value)  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(andLeft)  #594 (line in Coconut source)


_coconut_typevar_P_8 = _coconut.typing.TypeVar("_coconut_typevar_P_8", infer_variance=True)  #601 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #601 (line in Coconut source)

def andRight(r: Refined[And[T.Any, _coconut_typevar_P_8], _coconut_typevar_A_10]) -> Refined[_coconut_typevar_P_8, _coconut_typevar_A_10]:  #601 (line in Coconut source)
    """
    andRight :: Refined (And l r) x -> Refined r x
    """  #604 (line in Coconut source)
    return Refined(r.predicate.right, r.value)  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(andRight)  #601 (line in Coconut source)


_coconut_typevar_P_9 = _coconut.typing.TypeVar("_coconut_typevar_P_9", infer_variance=True)  #608 (line in Coconut source)
_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #608 (line in Coconut source)
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #608 (line in Coconut source)

def leftOr(right: _coconut_typevar_Q_0, r: Refined[_coconut_typevar_P_9, _coconut_typevar_A_11]) -> Refined[Or[_coconut_typevar_P_9, _coconut_typevar_Q_0], _coconut_typevar_A_11]:  #608 (line in Coconut source)
    """
    leftOr :: Refined l x -> Refined (Or l r) x
    """  #611 (line in Coconut source)
    return Refined(Or(r.predicate, right), r.value)  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftOr)  #608 (line in Coconut source)


_coconut_typevar_P_10 = _coconut.typing.TypeVar("_coconut_typevar_P_10", infer_variance=True)  #615 (line in Coconut source)
_coconut_typevar_Q_1 = _coconut.typing.TypeVar("_coconut_typevar_Q_1", infer_variance=True)  #615 (line in Coconut source)
_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #615 (line in Coconut source)

def rightOr(left: _coconut_typevar_P_10, r: Refined[_coconut_typevar_Q_1, _coconut_typevar_A_12]) -> Refined[Or[_coconut_typevar_P_10, _coconut_typevar_Q_1], _coconut_typevar_A_12]:  #615 (line in Coconut source)
    """
    rightOr :: Refined r x -> Refined (Or l r) x
    """  #618 (line in Coconut source)
    return Refined(Or(left, r.predicate), r.value)  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightOr)  #615 (line in Coconut source)


_coconut_typevar_P_11 = _coconut.typing.TypeVar("_coconut_typevar_P_11", infer_variance=True)  #622 (line in Coconut source)
_coconut_typevar_Q_2 = _coconut.typing.TypeVar("_coconut_typevar_Q_2", infer_variance=True)  #622 (line in Coconut source)
_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #622 (line in Coconut source)

def weakenAndLeft(  #622 (line in Coconut source)
    predicate: _coconut_typevar_P_11,  #623 (line in Coconut source)
    r: Refined[And[T.Any, _coconut_typevar_Q_2], _coconut_typevar_A_13]  #624 (line in Coconut source)
    ) -> Refined[And[_coconut_typevar_P_11, _coconut_typevar_Q_2], _coconut_typevar_A_13]:  #625 (line in Coconut source)
    """
    weakenAndLeft :: Weaken from to => Refined (And from x) a -> Refined (And to x) a
    """  #628 (line in Coconut source)
    return Refined(And(weaken(predicate, andLeft(r)).predicate, r.predicate.right), r.value)  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weakenAndLeft)  #622 (line in Coconut source)


_coconut_typevar_P_12 = _coconut.typing.TypeVar("_coconut_typevar_P_12", infer_variance=True)  #632 (line in Coconut source)
_coconut_typevar_Q_3 = _coconut.typing.TypeVar("_coconut_typevar_Q_3", infer_variance=True)  #632 (line in Coconut source)
_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #632 (line in Coconut source)

def weakenAndRight(  #632 (line in Coconut source)
    predicate: _coconut_typevar_Q_3,  #633 (line in Coconut source)
    r: Refined[And[_coconut_typevar_P_12, T.Any], _coconut_typevar_A_14]  #634 (line in Coconut source)
    ) -> Refined[And[_coconut_typevar_P_12, _coconut_typevar_Q_3], _coconut_typevar_A_14]:  #635 (line in Coconut source)
    """
    weakenAndRight :: Weaken from to => Refined (And x from) a -> Refined (And x to) a
    """  #638 (line in Coconut source)
    return Refined(And(r.predicate.left, weaken(predicate, andRight(r)).predicate), r.value)  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weakenAndRight)  #632 (line in Coconut source)


_coconut_typevar_P_13 = _coconut.typing.TypeVar("_coconut_typevar_P_13", infer_variance=True)  #642 (line in Coconut source)
_coconut_typevar_Q_4 = _coconut.typing.TypeVar("_coconut_typevar_Q_4", infer_variance=True)  #642 (line in Coconut source)
_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #642 (line in Coconut source)

def weakenOrLeft(  #642 (line in Coconut source)
    predicate: _coconut_typevar_P_13,  #643 (line in Coconut source)
    r: Refined[Or[T.Any, _coconut_typevar_Q_4], _coconut_typevar_A_15]  #644 (line in Coconut source)
    ) -> Refined[Or[_coconut_typevar_P_13, _coconut_typevar_Q_4], _coconut_typevar_A_15]:  #645 (line in Coconut source)
    """
    weakenOrLeft :: Weaken from to => Refined (Or from x) a -> Refined (Or to x) a
    """  #648 (line in Coconut source)
    return Refined(  #649 (line in Coconut source)
        Or(  #650 (line in Coconut source)
            weaken(predicate, Refined(r.predicate.left, r.value)).predicate,  #651 (line in Coconut source)
            r.predicate.right),  #652 (line in Coconut source)
        r.value)  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weakenOrLeft)  #642 (line in Coconut source)


_coconut_typevar_P_14 = _coconut.typing.TypeVar("_coconut_typevar_P_14", infer_variance=True)  #658 (line in Coconut source)
_coconut_typevar_Q_5 = _coconut.typing.TypeVar("_coconut_typevar_Q_5", infer_variance=True)  #658 (line in Coconut source)
_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #658 (line in Coconut source)

def weakenOrRight(  #658 (line in Coconut source)
    predicate: _coconut_typevar_Q_5,  #659 (line in Coconut source)
    r: Refined[Or[_coconut_typevar_P_14, T.Any], _coconut_typevar_A_16]  #660 (line in Coconut source)
    ) -> Refined[Or[_coconut_typevar_P_14, _coconut_typevar_Q_5], _coconut_typevar_A_16]:  #661 (line in Coconut source)
    """
    weakenOrRight :: Weaken from to => Refined (Or x from) a -> Refined (Or x to) a
    """  #664 (line in Coconut source)
    return Refined(  #665 (line in Coconut source)
        Or(  #666 (line in Coconut source)
            r.predicate.left,  #667 (line in Coconut source)
            weaken(predicate, Refined(r.predicate.right, r.value)).predicate),  #668 (line in Coconut source)
        r.value)  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weakenOrRight)  #658 (line in Coconut source)


_coconut_typevar_P_15 = _coconut.typing.TypeVar("_coconut_typevar_P_15", infer_variance=True)  #674 (line in Coconut source)
_coconut_typevar_Q_6 = _coconut.typing.TypeVar("_coconut_typevar_Q_6", infer_variance=True)  #674 (line in Coconut source)
_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #674 (line in Coconut source)

@_coconut_tco  #680 (line in Coconut source)
def strengthen(  #674 (line in Coconut source)
    predicate: _coconut_typevar_Q_6,  #675 (line in Coconut source)
    r: Refined[_coconut_typevar_P_15, _coconut_typevar_A_17]  #676 (line in Coconut source)
    ) -> Either[RefineException, Refined[And[_coconut_typevar_P_15, _coconut_typevar_Q_6], _coconut_typevar_A_17]]:  #677 (line in Coconut source)
    """
    strengthen :: (Predicate p x, Predicate p' x) => Refined p x -> Either RefineException (Refined (p && p') x)
    """  #680 (line in Coconut source)
    return _coconut_tail_call_of(_refined)(validate(predicate, r.value), And(r.predicate, predicate), r.value)  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strengthen)  #674 (line in Coconut source)


__all__ = [  #684 (line in Coconut source)
    "Refined",  #685 (line in Coconut source)
    "RefineException",  #686 (line in Coconut source)
    "RefineNotException",  #687 (line in Coconut source)
    "RefineAndException",  #688 (line in Coconut source)
    "RefineOrException",  #689 (line in Coconut source)
    "RefineXorException",  #690 (line in Coconut source)
    "RefineOtherException",  #691 (line in Coconut source)
    "RefineSomeException",  #692 (line in Coconut source)
    "displayRefineException",  #693 (line in Coconut source)
    "throwRefineOtherException",  #694 (line in Coconut source)
    "throwRefineSomeException",  #695 (line in Coconut source)
    "success",  #696 (line in Coconut source)
    "unrefine",  #697 (line in Coconut source)
    "validate",  #698 (line in Coconut source)
    "reifyPredicate",  #699 (line in Coconut source)
    "refine",  #700 (line in Coconut source)
    "refine_",  #701 (line in Coconut source)
    "refineThrow",  #702 (line in Coconut source)
    "refineFail",  #703 (line in Coconut source)
    "refineError",  #704 (line in Coconut source)
    "refineEither",  #705 (line in Coconut source)
    "IdPred",  #706 (line in Coconut source)
    "Not",  #707 (line in Coconut source)
    "And",  #708 (line in Coconut source)
    "Or",  #709 (line in Coconut source)
    "Xor",  #710 (line in Coconut source)
    "LessThan",  #711 (line in Coconut source)
    "GreaterThan",  #712 (line in Coconut source)
    "From",  #713 (line in Coconut source)
    "To",  #714 (line in Coconut source)
    "FromTo",  #715 (line in Coconut source)
    "NegativeFromTo",  #716 (line in Coconut source)
    "EqualTo",  #717 (line in Coconut source)
    "NotEqualTo",  #718 (line in Coconut source)
    "DivisibleBy",  #719 (line in Coconut source)
    "Odd",  #720 (line in Coconut source)
    "Even",  #721 (line in Coconut source)
    "NaN",  #722 (line in Coconut source)
    "Infinite",  #723 (line in Coconut source)
    "Positive",  #724 (line in Coconut source)
    "NonPositive",  #725 (line in Coconut source)
    "Negative",  #726 (line in Coconut source)
    "NonNegative",  #727 (line in Coconut source)
    "ZeroToOne",  #728 (line in Coconut source)
    "NonZero",  #729 (line in Coconut source)
    "SizeLessThan",  #730 (line in Coconut source)
    "SizeGreaterThan",  #731 (line in Coconut source)
    "SizeEqualTo",  #732 (line in Coconut source)
    "Empty",  #733 (line in Coconut source)
    "NonEmpty",  #734 (line in Coconut source)
    "Ascending",  #735 (line in Coconut source)
    "Descending",  #736 (line in Coconut source)
    "weaken",  #737 (line in Coconut source)
    "andLeft",  #738 (line in Coconut source)
    "andRight",  #739 (line in Coconut source)
    "leftOr",  #740 (line in Coconut source)
    "rightOr",  #741 (line in Coconut source)
    "weakenAndLeft",  #742 (line in Coconut source)
    "weakenAndRight",  #743 (line in Coconut source)
    "weakenOrLeft",  #744 (line in Coconut source)
    "weakenOrRight",  #745 (line in Coconut source)
    "strengthen"]  #746 (line in Coconut source)
