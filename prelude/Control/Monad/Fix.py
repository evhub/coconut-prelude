#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa20e220f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Monad/Fix.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Fix: monadic fixed points (MonadFix).

Python is strict, so as with Data.Function.fix, the function receives a
thunk for its own result rather than the result itself: call it (only
from inside something lazy, like a lambda) to get the value. Forcing it
too early raises NonTermination (FixIOException in IO).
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.instances import defines  #12 (line in Coconut source)
from prelude.base.instances import method  #12 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import rebuild  #13 (line in Coconut source)
from prelude.base.types import _Knot  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.io import fixIO  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Data.Function import fix  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Maybe import isJust  #17 (line in Coconut source)


@_coconut_tco  #20 (line in Coconut source)
def mfix(func: _coconut.typing.Callable[[_coconut.typing.Callable[[], T.Any]], T.Any]) -> T.Any:  #20 (line in Coconut source)
    """
    mfix :: MonadFix m => (a -> m a) -> m a
    -- the monadic fixed point of func: a type's __mfix__(func) static
    --  method defines it (IO, State, and Reader have one); lists tie each
    --  element separately, functions tie a knot per argument, and other
    --  monads (Maybe, Either, Identity, …) tie the knot to the result's
    --  value; e.g. mfix(xs => Just(lazy_cons(1, xs))) is an infinite
    --  stream of 1s inside a Just
    """  #29 (line in Coconut source)
    knot = _Knot()  #30 (line in Coconut source)
    _coconut_case_match_to_0 = func(knot)  #31 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #32 (line in Coconut source)
        _coconut_match_set_name_m = _coconut_sentinel  #32 (line in Coconut source)
        m = _coconut_sentinel  #32 (line in Coconut source)
    _coconut_match_set_name_m = _coconut_case_match_to_0  #32 (line in Coconut source)
    _coconut_case_match_check_0 = True  #32 (line in Coconut source)
    if _coconut_case_match_check_0:  #32 (line in Coconut source)
        m = _coconut_match_set_name_m  #32 (line in Coconut source)
    if _coconut_case_match_check_0 and not ((defines)(m, "__mfix__")):  #32 (line in Coconut source)
        _coconut_case_match_check_0 = False  #32 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #32 (line in Coconut source)
        if TYPE_CHECKING:  #32 (line in Coconut source)
            assert (defines)(m, "__mfix__")  #32 (line in Coconut source)
        return _coconut_tail_call_of(method(type(m), "__mfix__"))(func)  #33 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #34 (line in Coconut source)
        if TYPE_CHECKING:  #34 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #34 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #34 (line in Coconut source)
            xs = _coconut_sentinel  #34 (line in Coconut source)
        if (isinstance)(_coconut_case_match_to_0, (list, tuple, str)):  #34 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_case_match_to_0  #34 (line in Coconut source)
            _coconut_case_match_check_0 = True  #34 (line in Coconut source)
        if _coconut_case_match_check_0:  #34 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #34 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #34 (line in Coconut source)
            @_coconut_tco  #35 (line in Coconut source)
            def element(i: int) -> T.Any:  #35 (line in Coconut source)
                knot_i = _Knot()  #36 (line in Coconut source)
                ys = func(knot_i)  #37 (line in Coconut source)
                if i < len(ys):  #38 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(knot_i.tie(ys[i]))  #38 (line in Coconut source)
                return nothing  #38 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(element, None, lambda: {"int": lambda: int, "T": lambda: T})  #35 (line in Coconut source)


            return _coconut_tail_call_of((rebuild))(xs,  #40 (line in Coconut source)
                (map)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")),  #44 (line in Coconut source)
                (takewhile)(isJust,  #43 (line in Coconut source)
                (map)(element,  #42 (line in Coconut source)
                count()))))  #41 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #47 (line in Coconut source)
        if TYPE_CHECKING:  #47 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #47 (line in Coconut source)
            _coconut_match_set_name_reader = _coconut_sentinel  #47 (line in Coconut source)
            reader = _coconut_sentinel  #47 (line in Coconut source)
        if (callable)(_coconut_case_match_to_0):  #47 (line in Coconut source)
            _coconut_match_set_name_reader = _coconut_case_match_to_0  #47 (line in Coconut source)
            _coconut_case_match_check_0 = True  #47 (line in Coconut source)
        if _coconut_case_match_check_0:  #47 (line in Coconut source)
            reader = _coconut_match_set_name_reader  #47 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #47 (line in Coconut source)
            @_coconut_tco  #48 (line in Coconut source)
            def run(r: T.Any) -> T.Any:  #48 (line in Coconut source)
                knot_r = _Knot()  #49 (line in Coconut source)
                return _coconut_tail_call_of(knot_r.tie)(func(knot_r)(r))  #50 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"T": lambda: T})  #48 (line in Coconut source)


            return run  #52 (line in Coconut source)
    if TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #53 (line in Coconut source)
    m = _coconut_case_match_to_0  #53 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(knot.tie, m)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mfix)  #20 (line in Coconut source)


__all__ = ["mfix", "fix", "fixIO"]  #57 (line in Coconut source)
