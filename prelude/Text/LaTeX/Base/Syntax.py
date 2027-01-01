#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf674055a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Base/Syntax.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""
Text.LaTeX.Base.Syntax (the HaTeX package): LaTeX as a tree, and functions
that look for things in it or change them.

    lookForCommand("section", section("One") <> section("Two"))
    # [(FixArg(arg=TeXRaw(text='One')),), (FixArg(arg=TeXRaw(text='Two')),)]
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.classes import liftA2  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.foldable import traverse  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #14 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import CustomMeasure  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Cm  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Dollar  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import DoubleDollar  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Em  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Ex  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import FixArg  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import In  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import MathType  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Measure  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Mm  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import MOptArg  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import MParArg  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import MSymArg  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import OptArg  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import ParArg  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Parentheses  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Pt  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Square  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import SymArg  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXArg  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXBraces  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComm  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComment  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXCommS  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXEmpty  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXEnv  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXLineBreak  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXMath  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXSeq  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import joined  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftListL  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import protectString  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import spine  #15 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def between(c: T.Any, l1: T.Any, l2: T.Any) -> T.Any:  #55 (line in Coconut source)
    """
    between :: Monoid m => m -> m -> m -> m
    -- l1 and l2, with c between them
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(liftListL)(joined, (l1, c, l2))  #60 (line in Coconut source)


#: protectText :: Text -> Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #55 (line in Coconut source)


protectText = protectString  #64 (line in Coconut source)


# Looking for things:


if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def insides(l: LaTeX) -> _coconut.typing.Iterable[LaTeX]:  #70 (line in Coconut source)
        """What's in a piece of LaTeX, except for its arguments."""  #70 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TeXEnv, 'TeXEnv', 3)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TeXMath, 'TeXMath', 2)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TeXBraces, 'TeXBraces', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, TeXSeq, 'TeXSeq', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        if _coconut.isinstance(l, TeXEnv):  #73 (line in Coconut source)
            _coconut_case_body_0 = _coconut.data_fields_tuple(_coconut.fields_of(TeXEnv)(l))[2]  #73 (line in Coconut source)
            return [_coconut_case_body_0,]  #73 (line in Coconut source)
        if _coconut.isinstance(l, TeXMath):  #74 (line in Coconut source)
            _coconut_case_body_1 = _coconut.data_fields_tuple(_coconut.fields_of(TeXMath)(l))[1]  #74 (line in Coconut source)
            return [_coconut_case_body_1,]  #74 (line in Coconut source)
        if _coconut.isinstance(l, TeXBraces):  #75 (line in Coconut source)
            _coconut_case_body_2 = _coconut.data_fields_tuple(_coconut.fields_of(TeXBraces)(l))[0]  #75 (line in Coconut source)
            return [_coconut_case_body_2,]  #75 (line in Coconut source)
        if _coconut.isinstance(l, TeXSeq):  #76 (line in Coconut source)
            _coconut_case_l_0 = l  #76 (line in Coconut source)
            return spine(_coconut_case_l_0)  #76 (line in Coconut source)
        return []  #77 (line in Coconut source)


else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('0 l', {"l": 'LaTeX', "return": '_coconut.typing.Iterable[LaTeX]'})  #70 (line in Coconut source)
    def insides(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """What's in a piece of LaTeX, except for its arguments."""  #70 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #70 (line in Coconut source)
        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TeXEnv if TYPE_CHECKING or _coconut_type(TeXEnv) is _coconut_type else _coconut_checkable(TeXEnv)):  #73 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, TeXEnv, 'TeXEnv', 3)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #73 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_1[2]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #73 (line in Coconut source)
                        _coconut_match_check_0 = None  #73 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, TeXEnv, 'TeXEnv', 3, ())  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                body = _coconut_match_set_name_body  #73 (line in Coconut source)

                return [body,]  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, TeXMath if TYPE_CHECKING or _coconut_type(TeXMath) is _coconut_type else _coconut_checkable(TeXMath)):  #74 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, TeXMath, 'TeXMath', 2)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_3[1]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_0 = True  #74 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #74 (line in Coconut source)
                        _coconut_match_check_0 = None  #74 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, TeXMath, 'TeXMath', 2, ())  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                body = _coconut_match_set_name_body  #74 (line in Coconut source)

                return [body,]  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, TeXBraces if TYPE_CHECKING or _coconut_type(TeXBraces) is _coconut_type else _coconut_checkable(TeXBraces)):  #75 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, TeXBraces, 'TeXBraces', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_5[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #75 (line in Coconut source)
                        _coconut_match_check_0 = None  #75 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, TeXBraces, 'TeXBraces', 1, ())  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                body = _coconut_match_set_name_body  #75 (line in Coconut source)

                return [body,]  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, TeXSeq if TYPE_CHECKING or _coconut_type(TeXSeq) is _coconut_type else _coconut_checkable(TeXSeq)):  #76 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_6  #76 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, TeXSeq, 'TeXSeq', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #76 (line in Coconut source)
                        _coconut_match_check_0 = None  #76 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, TeXSeq, 'TeXSeq', 2, ())  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                l = _coconut_match_set_name_l  #76 (line in Coconut source)

                return _coconut_tail_call_of(spine)(l)  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)

                return []  #77 (line in Coconut source)



        if not _coconut_match_check_0:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def insides', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #70 (line in Coconut source)




if TYPE_CHECKING:  #80 (line in Coconut source)
    def _arguments(l: LaTeX) -> _coconut.typing.Sequence[TeXArg]:  #80 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, TeXComm, 'TeXComm', 2)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TeXEnv, 'TeXEnv', 3)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        if _coconut.isinstance(l, TeXComm):  #82 (line in Coconut source)
            _coconut_case_args_0 = _coconut.data_fields_tuple(_coconut.fields_of(TeXComm)(l))[1]  #82 (line in Coconut source)
            return _coconut_case_args_0  #82 (line in Coconut source)
        if _coconut.isinstance(l, TeXEnv):  #83 (line in Coconut source)
            _coconut_case_args_1 = _coconut.data_fields_tuple(_coconut.fields_of(TeXEnv)(l))[1]  #83 (line in Coconut source)
            return _coconut_case_args_1  #83 (line in Coconut source)
        return ()  #84 (line in Coconut source)


else:  #80 (line in Coconut source)
    @_coconut_match_params('1 l', {"l": 'LaTeX', "return": '_coconut.typing.Sequence[TeXArg]'})  #80 (line in Coconut source)
    def _arguments(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        if not _coconut_match_check_1:  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, TeXComm if TYPE_CHECKING or _coconut_type(TeXComm) is _coconut_type else _coconut_checkable(TeXComm)):  #82 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, TeXComm, 'TeXComm', 2)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_9[1]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_1 = True  #82 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #82 (line in Coconut source)
                        _coconut_match_check_1 = None  #82 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, TeXComm, 'TeXComm', 2, ())  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                args = _coconut_match_set_name_args  #82 (line in Coconut source)

                return args  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, TeXEnv if TYPE_CHECKING or _coconut_type(TeXEnv) is _coconut_type else _coconut_checkable(TeXEnv)):  #83 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, TeXEnv, 'TeXEnv', 3)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_11[1]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #83 (line in Coconut source)
                        _coconut_match_check_1 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, TeXEnv, 'TeXEnv', 3, ())  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                args = _coconut_match_set_name_args  #83 (line in Coconut source)

                return args  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)

                return ()  #84 (line in Coconut source)



        if not _coconut_match_check_1:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arguments', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #80 (line in Coconut source)




if TYPE_CHECKING:  #87 (line in Coconut source)
    def in_argument(arg: TeXArg) -> _coconut.typing.Sequence[LaTeX]:  #87 (line in Coconut source)
        """The pieces of LaTeX in an argument."""  #87 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, MOptArg, 'MOptArg', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, MSymArg, 'MSymArg', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, MParArg, 'MParArg', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        if _coconut.isinstance(arg, MOptArg):  #90 (line in Coconut source)
            _coconut_case_ls_0 = _coconut.data_fields_tuple(_coconut.fields_of(MOptArg)(arg))[0]  #90 (line in Coconut source)
            return _coconut_case_ls_0  #90 (line in Coconut source)
        if _coconut.isinstance(arg, MSymArg):  #91 (line in Coconut source)
            _coconut_case_ls_1 = _coconut.data_fields_tuple(_coconut.fields_of(MSymArg)(arg))[0]  #91 (line in Coconut source)
            return _coconut_case_ls_1  #91 (line in Coconut source)
        if _coconut.isinstance(arg, MParArg):  #92 (line in Coconut source)
            _coconut_case_ls_2 = _coconut.data_fields_tuple(_coconut.fields_of(MParArg)(arg))[0]  #92 (line in Coconut source)
            return _coconut_case_ls_2  #92 (line in Coconut source)
        return (arg.arg,)  #93 (line in Coconut source)


else:  #87 (line in Coconut source)
    @_coconut_match_params('0 arg', {"arg": 'TeXArg', "return": '_coconut.typing.Sequence[LaTeX]'})  #87 (line in Coconut source)
    def in_argument(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """The pieces of LaTeX in an argument."""  #87 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        if not _coconut_match_check_2:  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, MOptArg if TYPE_CHECKING or _coconut_type(MOptArg) is _coconut_type else _coconut_checkable(MOptArg)):  #90 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, MOptArg, 'MOptArg', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_ls = _coconut_match_temp_13[0]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_2 = True  #90 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #90 (line in Coconut source)
                        _coconut_match_check_2 = None  #90 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_12, MOptArg, 'MOptArg', 1, ())  #90 (line in Coconut source)
            if _coconut_match_check_2:  #90 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #90 (line in Coconut source)

                return ls  #90 (line in Coconut source)

        if not _coconut_match_check_2:  #91 (line in Coconut source)
            if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, MSymArg if TYPE_CHECKING or _coconut_type(MSymArg) is _coconut_type else _coconut_checkable(MSymArg)):  #91 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, MSymArg, 'MSymArg', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #91 (line in Coconut source)
                        _coconut_match_set_name_ls = _coconut_match_temp_15[0]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_2 = True  #91 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #91 (line in Coconut source)
                        _coconut_match_check_2 = None  #91 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_14, MSymArg, 'MSymArg', 1, ())  #91 (line in Coconut source)
            if _coconut_match_check_2:  #91 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #91 (line in Coconut source)

                return ls  #91 (line in Coconut source)

        if not _coconut_match_check_2:  #92 (line in Coconut source)
            if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, MParArg if TYPE_CHECKING or _coconut_type(MParArg) is _coconut_type else _coconut_checkable(MParArg)):  #92 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, MParArg, 'MParArg', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_ls = _coconut_match_temp_17[0]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_2 = True  #92 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #92 (line in Coconut source)
                        _coconut_match_check_2 = None  #92 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_16, MParArg, 'MParArg', 1, ())  #92 (line in Coconut source)
            if _coconut_match_check_2:  #92 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #92 (line in Coconut source)

                return ls  #92 (line in Coconut source)

        if not _coconut_match_check_2:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #93 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_18  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_2 = True  #93 (line in Coconut source)
            if _coconut_match_check_2:  #93 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #93 (line in Coconut source)

                return (arg.arg,)  #93 (line in Coconut source)



        if not _coconut_match_check_2:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def in_argument', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #87 (line in Coconut source)




def _everything(l: LaTeX) -> _coconut.typing.Iterable[LaTeX]:  #96 (line in Coconut source)
    """A piece of LaTeX and all that's in it, from left to right."""  #97 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [l,], lambda: flatten(  #98 (line in Coconut source)
        map(_everything, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: flatten(map(in_argument, _arguments(l))), lambda: insides(l)))))))))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_everything)  #96 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    _Command = _coconut.TypeAliasType("_Command", '(_coconut.typing.Tuple[str, _coconut.typing.Sequence[TeXArg]])')  # type: _coconut.typing.TypeAlias  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    _Command = _coconut_type_alias('_Command', '(_coconut.typing.Tuple[str, _coconut.typing.Sequence[TeXArg]])', _coconut.globals())  #103 (line in Coconut source)

if TYPE_CHECKING:  #104 (line in Coconut source)
    _Environment = _coconut.TypeAliasType("_Environment", '(_coconut.typing.Tuple[str, _coconut.typing.Sequence[TeXArg], LaTeX])')  # type: _coconut.typing.TypeAlias  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    _Environment = _coconut_type_alias('_Environment', '(_coconut.typing.Tuple[str, _coconut.typing.Sequence[TeXArg], LaTeX])', _coconut.globals())  #104 (line in Coconut source)



def matchCommand(func: _coconut.typing.Callable[[str], bool], l: LaTeX) -> _coconut.typing.Sequence[_Command]:  #107 (line in Coconut source)
    """
    matchCommand :: (String -> Bool) -> LaTeX -> [(String, [TeXArg])]
    -- the commands whose names match, with their arguments
    """  #111 (line in Coconut source)
    return [  #112 (line in Coconut source)
        found for x in _everything(l) for found in _as_command(x) if func(found[0])]  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchCommand)  #107 (line in Coconut source)


if TYPE_CHECKING:  #117 (line in Coconut source)
    def _as_command(l: LaTeX) -> _coconut.typing.Sequence[_Command]:  #117 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, TeXComm, 'TeXComm', 2)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, TeXCommS, 'TeXCommS', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        if _coconut.isinstance(l, TeXComm):  #119 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(TeXComm)(l))[0]  #119 (line in Coconut source)
            args = _coconut.data_fields_tuple(_coconut.fields_of(TeXComm)(l))[1]  #119 (line in Coconut source)
            return [(_coconut_case_name_0, args),]  #119 (line in Coconut source)
        if _coconut.isinstance(l, TeXCommS):  #120 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(TeXCommS)(l))[0]  #120 (line in Coconut source)
            return [(_coconut_case_name_1, ()),]  #120 (line in Coconut source)
        return []  #121 (line in Coconut source)


else:  #117 (line in Coconut source)
    @_coconut_match_params('1 l', {"l": 'LaTeX', "return": '_coconut.typing.Sequence[_Command]'})  #117 (line in Coconut source)
    def _as_command(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        if not _coconut_match_check_3:  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, TeXComm if TYPE_CHECKING or _coconut_type(TeXComm) is _coconut_type else _coconut_checkable(TeXComm)):  #119 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, TeXComm, 'TeXComm', 2)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_20[0]  #119 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_20[1]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_3 = True  #119 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #119 (line in Coconut source)
                        _coconut_match_check_3 = None  #119 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_19, TeXComm, 'TeXComm', 2, ())  #119 (line in Coconut source)
            if _coconut_match_check_3:  #119 (line in Coconut source)
                name = _coconut_match_set_name_name  #119 (line in Coconut source)
                args = _coconut_match_set_name_args  #119 (line in Coconut source)

                return [(name, args),]  #119 (line in Coconut source)

        if not _coconut_match_check_3:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, TeXCommS if TYPE_CHECKING or _coconut_type(TeXCommS) is _coconut_type else _coconut_checkable(TeXCommS)):  #120 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, TeXCommS, 'TeXCommS', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_22[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_3 = True  #120 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #120 (line in Coconut source)
                        _coconut_match_check_3 = None  #120 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_21, TeXCommS, 'TeXCommS', 1, ())  #120 (line in Coconut source)
            if _coconut_match_check_3:  #120 (line in Coconut source)
                name = _coconut_match_set_name_name  #120 (line in Coconut source)

                return [(name, ()),]  #120 (line in Coconut source)

        if not _coconut_match_check_3:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_3 = True  #121 (line in Coconut source)
            if _coconut_match_check_3:  #121 (line in Coconut source)

                return []  #121 (line in Coconut source)



        if not _coconut_match_check_3:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_command', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #117 (line in Coconut source)




def lookForCommand(name: str, l: LaTeX) -> _coconut.typing.Sequence[_coconut.typing.Sequence[TeXArg]]:  #124 (line in Coconut source)
    """
    lookForCommand :: String -> LaTeX -> [[TeXArg]]
    -- the arguments of each use of a command
    """  #128 (line in Coconut source)
    return [args for _, args in matchCommand((_coconut_complex_partial(_coconut.operator.eq, {1: name}, 2, ())), l)]  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookForCommand)  #124 (line in Coconut source)


def matchEnv(func: _coconut.typing.Callable[[str], bool], l: LaTeX) -> _coconut.typing.Sequence[_Environment]:  #132 (line in Coconut source)
    """
    matchEnv :: (String -> Bool) -> LaTeX -> [(String, [TeXArg], LaTeX)]
    -- the environments whose names match, with their arguments and what's in them
    """  #136 (line in Coconut source)
    return [  #137 (line in Coconut source)
        (x.name, x.args, x.body)  #138 (line in Coconut source)
        for x in _everything(l)  #139 (line in Coconut source)
        if (isinstance)(x, TeXEnv) and func(x.name)]  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchEnv)  #132 (line in Coconut source)


def lookForEnv(name: str, l: LaTeX) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[TeXArg], LaTeX])]:  #144 (line in Coconut source)
    """
    lookForEnv :: String -> LaTeX -> [([TeXArg], LaTeX)]
    """  #147 (line in Coconut source)
    return [(args, body) for _, args, body in matchEnv((_coconut_complex_partial(_coconut.operator.eq, {1: name}, 2, ())), l)]  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookForEnv)  #144 (line in Coconut source)


def getBody(l: LaTeX) -> Maybe[LaTeX]:  #151 (line in Coconut source)
    """
    getBody :: LaTeX -> Maybe LaTeX
    -- what's in the first document environment
    """  #155 (line in Coconut source)
    return next((Just(body) for _, body in lookForEnv("document", l)), nothing)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getBody)  #151 (line in Coconut source)


if TYPE_CHECKING:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def getPreamble(l: LaTeX) -> LaTeX:  #159 (line in Coconut source)
        """
    getPreamble :: LaTeX -> LaTeX
    -- everything that isn't in the document environment
    """  #159 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, TeXEnv, 'TeXEnv', 3)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, TeXSeq, 'TeXSeq', 2)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        if _coconut.isinstance(l, TeXEnv) and _coconut.bool():  #165 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(TeXEnv)(l))[0]  #165 (line in Coconut source)
            assert _coconut_case_item_0 == "document"  #165 (line in Coconut source)
            return TeXEmpty()  #165 (line in Coconut source)
        if _coconut.isinstance(l, TeXSeq):  #166 (line in Coconut source)
            _coconut_case_l_1 = l  #166 (line in Coconut source)
            return joined(map(getPreamble, spine(_coconut_case_l_1)))  #166 (line in Coconut source)
        _coconut_case_l_2 = _coconut_sentinel  #167 (line in Coconut source)
        return _coconut_case_l_2  #167 (line in Coconut source)


# Changing things:


else:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    @_coconut_match_params('0 l', {"l": 'LaTeX', "return": 'LaTeX'})  #159 (line in Coconut source)
    def getPreamble(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)
        """
    getPreamble :: LaTeX -> LaTeX
    -- everything that isn't in the document environment
    """  #159 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #159 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #159 (line in Coconut source)
        if not _coconut_match_check_4:  #165 (line in Coconut source)
            if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, TeXEnv if TYPE_CHECKING or _coconut_type(TeXEnv) is _coconut_type else _coconut_checkable(TeXEnv)):  #165 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, TeXEnv, 'TeXEnv', 3)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                    if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_24[0] == "document"):  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_4 = True  #165 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #165 (line in Coconut source)
                        _coconut_match_check_4 = None  #165 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_23, TeXEnv, 'TeXEnv', 3, ())  #165 (line in Coconut source)
            if _coconut_match_check_4:  #165 (line in Coconut source)

                return _coconut_tail_call_of(TeXEmpty)()  #165 (line in Coconut source)

        if not _coconut_match_check_4:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, TeXSeq if TYPE_CHECKING or _coconut_type(TeXSeq) is _coconut_type else _coconut_checkable(TeXSeq)):  #166 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_25  #166 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, TeXSeq, 'TeXSeq', 2)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_4 = True  #166 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #166 (line in Coconut source)
                        _coconut_match_check_4 = None  #166 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_25, TeXSeq, 'TeXSeq', 2, ())  #166 (line in Coconut source)
            if _coconut_match_check_4:  #166 (line in Coconut source)
                l = _coconut_match_set_name_l  #166 (line in Coconut source)

                return _coconut_tail_call_of(joined)(map(getPreamble, spine(l)))  #166 (line in Coconut source)

        if not _coconut_match_check_4:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #167 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #167 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_27  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_4 = True  #167 (line in Coconut source)
            if _coconut_match_check_4:  #167 (line in Coconut source)
                l = _coconut_match_set_name_l  #167 (line in Coconut source)

                return l  #167 (line in Coconut source)






        if not _coconut_match_check_4:  #159 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getPreamble', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #159 (line in Coconut source)




@_coconut_tco  #173 (line in Coconut source)
def texmap(cond: _coconut.typing.Callable[[LaTeX], bool], func: _coconut.typing.Callable[[LaTeX], LaTeX], l: LaTeX) -> LaTeX:  #173 (line in Coconut source)
    """
    texmap :: (LaTeX -> Bool) -> (LaTeX -> LaTeX) -> LaTeX -> LaTeX
    -- changes each piece of LaTeX that matches, but nothing that's in one
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(texmapM(cond, _coconut_base_compose(func, (Identity, 0, False)), l))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(texmap)  #173 (line in Coconut source)


if TYPE_CHECKING:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def texmapM(cond: _coconut.typing.Callable[[LaTeX], bool], func: _coconut.typing.Callable[[LaTeX], T.Any], l: LaTeX) -> T.Any:  #181 (line in Coconut source)
        """
    texmapM :: (Applicative m, Monad m) => (LaTeX -> Bool) -> (LaTeX -> m LaTeX) -> LaTeX -> m LaTeX
    """  #181 (line in Coconut source)

        _coconut_case_fields_13 = _coconut_match_fields(None, TeXComm, 'TeXComm', 2)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, TeXEnv, 'TeXEnv', 3)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, TeXMath, 'TeXMath', 2)  # type: _coconut_matched_fields  #195 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, TeXBraces, 'TeXBraces', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, TeXSeq, 'TeXSeq', 2)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        if cond(l):  #186 (line in Coconut source)
            return func(l)  #186 (line in Coconut source)
        if _coconut.isinstance(l, TeXComm):  #187 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(TeXComm)(l))[0]  #187 (line in Coconut source)
            _coconut_case_args_2 = _coconut.data_fields_tuple(_coconut.fields_of(TeXComm)(l))[1]  #187 (line in Coconut source)
            return fmap(  #187 (line in Coconut source)
                _coconut_base_compose(tuple, (_coconut_partial(TeXComm, _coconut_case_name_2), 0, False)), traverse(_coconut_partial(_in_arg, cond, func), _coconut_case_args_2))  #188 (line in Coconut source)
        if _coconut.isinstance(l, TeXEnv):  #190 (line in Coconut source)
            _coconut_case_name_3 = _coconut_case_args_3 = _coconut_case_body_3 = _coconut_sentinel  #190 (line in Coconut source)
            @_coconut_tco  #190 (line in Coconut source)
            def _coconut_lambda_0(args: T.Any, body: T.Any) -> LaTeX:  #191 (line in Coconut source)
                return _coconut_tail_call_of(TeXEnv)(_coconut_case_name_3, tuple(args), body)  #191 (line in Coconut source)
            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #190 (line in Coconut source)
                lambda: {"T": lambda: T, "LaTeX": lambda: LaTeX})  #191 (line in Coconut source)



            return liftA2(  #190 (line in Coconut source)
                (_coconut_lambda_0),  #191 (line in Coconut source)
                traverse(_coconut_partial(_in_arg, cond, func), _coconut_case_args_3),  #192 (line in Coconut source)
                texmapM(cond, func, _coconut_case_body_3))  #193 (line in Coconut source)
        if _coconut.isinstance(l, TeXMath):  #195 (line in Coconut source)
            kind = _coconut_case_body_4 = _coconut_sentinel  #195 (line in Coconut source)
            return fmap(_coconut_partial(TeXMath,  #195 (line in Coconut source)
                kind), texmapM(cond, func, _coconut_case_body_4))  #196 (line in Coconut source)
        if _coconut.isinstance(l, TeXBraces):  #198 (line in Coconut source)
            _coconut_case_body_5 = _coconut_sentinel  #198 (line in Coconut source)
            return fmap(TeXBraces, texmapM(cond, func, _coconut_case_body_5))  #198 (line in Coconut source)
        if _coconut.isinstance(l, TeXSeq):  #199 (line in Coconut source)
            _coconut_case_l_3 = _coconut_sentinel  #199 (line in Coconut source)
            return fmap(  #199 (line in Coconut source)
                _sequence, traverse(_coconut_partial(texmapM, cond, func), tuple(unfold(_coconut_partial(_until, cond), _coconut_case_l_3))))  #200 (line in Coconut source)
        _coconut_case_l_4 = _coconut_sentinel  #202 (line in Coconut source)
        return pure(_coconut_case_l_4)  #202 (line in Coconut source)


else:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    @_coconut_match_params('0 cond, func, l', {"cond": '_coconut.typing.Callable[[LaTeX], bool]', "func": '_coconut.typing.Callable[[LaTeX], T.Any]', "l": 'LaTeX', "return": 'T.Any'})  #181 (line in Coconut source)
    def texmapM(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)
        """
    texmapM :: (Applicative m, Monad m) => (LaTeX -> Bool) -> (LaTeX -> m LaTeX) -> LaTeX -> m LaTeX
    """  #181 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #181 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #181 (line in Coconut source)
        if not _coconut_match_check_5:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("cond" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("l" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cond")  #186 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #186 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("l")  #186 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_match_temp_28  #186 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_29  #186 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_30  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_5 = True  #186 (line in Coconut source)
            if _coconut_match_check_5:  #186 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #186 (line in Coconut source)
                func = _coconut_match_set_name_func  #186 (line in Coconut source)
                l = _coconut_match_set_name_l  #186 (line in Coconut source)
                if cond(l):  #186 (line in Coconut source)

                    return _coconut_tail_call_of(func)(l)  #186 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    _coconut_match_check_5 = False  #186 (line in Coconut source)

        if not _coconut_match_check_5:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("cond" not in _coconut_match_kwargs) and ("func" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_match_args[0]  #187 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #187 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, TeXComm if TYPE_CHECKING or _coconut_type(TeXComm) is _coconut_type else _coconut_checkable(TeXComm)):  #187 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, TeXComm, 'TeXComm', 2)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #187 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_32[0]  #187 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_32[1]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_5 = True  #187 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #187 (line in Coconut source)
                        _coconut_match_check_5 = None  #187 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_31, TeXComm, 'TeXComm', 2, ())  #187 (line in Coconut source)
            if _coconut_match_check_5:  #187 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #187 (line in Coconut source)
                func = _coconut_match_set_name_func  #187 (line in Coconut source)
                name = _coconut_match_set_name_name  #187 (line in Coconut source)
                args = _coconut_match_set_name_args  #187 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(  #187 (line in Coconut source)
                    _coconut_base_compose(tuple,  #188 (line in Coconut source)
                    (_coconut_partial(  #187 (line in Coconut source)
                    TeXComm, name), 0, False)), traverse(_coconut_partial(_in_arg, cond, func), args))  #188 (line in Coconut source)

        if not _coconut_match_check_5:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("cond" not in _coconut_match_kwargs) and ("func" not in _coconut_match_kwargs):  #190 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_match_args[0]  #190 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #190 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, TeXEnv if TYPE_CHECKING or _coconut_type(TeXEnv) is _coconut_type else _coconut_checkable(TeXEnv)):  #190 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, TeXEnv, 'TeXEnv', 3)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #190 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_34[0]  #190 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_34[1]  #190 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_34[2]  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_5 = True  #190 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #190 (line in Coconut source)
                        _coconut_match_check_5 = None  #190 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_33, TeXEnv, 'TeXEnv', 3, ())  #190 (line in Coconut source)
            if _coconut_match_check_5:  #190 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #190 (line in Coconut source)
                func = _coconut_match_set_name_func  #190 (line in Coconut source)
                name = _coconut_match_set_name_name  #190 (line in Coconut source)
                args = _coconut_match_set_name_args  #190 (line in Coconut source)
                body = _coconut_match_set_name_body  #190 (line in Coconut source)

                @_coconut_tco  #190 (line in Coconut source)
                def _coconut_lambda_0(args: T.Any, body: T.Any) -> LaTeX:  #191 (line in Coconut source)
                    return _coconut_tail_call_of(TeXEnv)(name, tuple(args), body)  #191 (line in Coconut source)
                if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #190 (line in Coconut source)
                    lambda: {"T": lambda: T, "LaTeX": lambda: LaTeX})  #191 (line in Coconut source)



                return _coconut_tail_call_of(liftA2)((_coconut_lambda_0),  #190 (line in Coconut source)
                    traverse(_coconut_partial(_in_arg, cond, func), args),  #192 (line in Coconut source)
                    texmapM(cond, func, body))  #193 (line in Coconut source)

        if not _coconut_match_check_5:  #195 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #195 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("cond" not in _coconut_match_kwargs) and ("func" not in _coconut_match_kwargs):  #195 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_match_args[0]  #195 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #195 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, TeXMath if TYPE_CHECKING or _coconut_type(TeXMath) is _coconut_type else _coconut_checkable(TeXMath)):  #195 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, TeXMath, 'TeXMath', 2)  # type: _coconut_matched_fields  #195 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #195 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_36[0]  #195 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_36[1]  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_5 = True  #195 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #195 (line in Coconut source)
                        _coconut_match_check_5 = None  #195 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_35, TeXMath, 'TeXMath', 2, ())  #195 (line in Coconut source)
            if _coconut_match_check_5:  #195 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #195 (line in Coconut source)
                func = _coconut_match_set_name_func  #195 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #195 (line in Coconut source)
                body = _coconut_match_set_name_body  #195 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_partial(TeXMath,  #195 (line in Coconut source)
                    kind), texmapM(cond, func, body))  #196 (line in Coconut source)

        if not _coconut_match_check_5:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("cond" not in _coconut_match_kwargs) and ("func" not in _coconut_match_kwargs):  #198 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_match_args[0]  #198 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #198 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2]  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, TeXBraces if TYPE_CHECKING or _coconut_type(TeXBraces) is _coconut_type else _coconut_checkable(TeXBraces)):  #198 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, TeXBraces, 'TeXBraces', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #198 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_38[0]  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_5 = True  #198 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #198 (line in Coconut source)
                        _coconut_match_check_5 = None  #198 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_37, TeXBraces, 'TeXBraces', 1, ())  #198 (line in Coconut source)
            if _coconut_match_check_5:  #198 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #198 (line in Coconut source)
                func = _coconut_match_set_name_func  #198 (line in Coconut source)
                body = _coconut_match_set_name_body  #198 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(TeXBraces, texmapM(cond, func, body))  #198 (line in Coconut source)

        if not _coconut_match_check_5:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("cond" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("l" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cond")  #199 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #199 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("l")  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, TeXSeq if TYPE_CHECKING or _coconut_type(TeXSeq) is _coconut_type else _coconut_checkable(TeXSeq)):  #199 (line in Coconut source)
                    _coconut_match_set_name_cond = _coconut_match_temp_39  #199 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_40  #199 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_41  #199 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, TeXSeq, 'TeXSeq', 2)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_5 = True  #199 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #199 (line in Coconut source)
                        _coconut_match_check_5 = None  #199 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_41, TeXSeq, 'TeXSeq', 2, ())  #199 (line in Coconut source)
            if _coconut_match_check_5:  #199 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #199 (line in Coconut source)
                func = _coconut_match_set_name_func  #199 (line in Coconut source)
                l = _coconut_match_set_name_l  #199 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(  #199 (line in Coconut source)
                    _sequence, traverse(_coconut_partial(texmapM, cond, func), tuple(unfold(_coconut_partial(_until, cond), l))))  #200 (line in Coconut source)

        if not _coconut_match_check_5:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("l" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("l")  #202 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_43  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_5 = True  #202 (line in Coconut source)
            if _coconut_match_check_5:  #202 (line in Coconut source)
                l = _coconut_match_set_name_l  #202 (line in Coconut source)

                return _coconut_tail_call_of(pure)(l)  #202 (line in Coconut source)



        if not _coconut_match_check_5:  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def texmapM', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #181 (line in Coconut source)




if TYPE_CHECKING:  #205 (line in Coconut source)
    def _until(cond: _coconut.typing.Callable[[LaTeX], bool], l: _coconut.typing.Optional[LaTeX]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[LaTeX, _coconut.typing.Optional[LaTeX]])]:  #205 (line in Coconut source)
        """What's in a sequence, up to a rest of it that matches as a whole."""  #205 (line in Coconut source)

        _coconut_case_fields_18 = _coconut_match_fields(None, TeXSeq, 'TeXSeq', 2)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        if l is None:  #208 (line in Coconut source)
            return None  #208 (line in Coconut source)
        if _coconut.isinstance(l, TeXSeq):  #209 (line in Coconut source)
            first = _coconut.data_fields_tuple(_coconut.fields_of(TeXSeq)(l))[0]  #209 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(TeXSeq)(l))[1]  #209 (line in Coconut source)
            _coconut_case_l_5 = l  #209 (line in Coconut source)
            if not cond(_coconut_case_l_5):  #209 (line in Coconut source)
                return (first, rest)  #209 (line in Coconut source)
        return (l, None)  #210 (line in Coconut source)


else:  #205 (line in Coconut source)
    @_coconut_match_params('0 cond, l', {"cond": '_coconut.typing.Callable[[LaTeX], bool]', "l": '_coconut.typing.Optional[LaTeX]', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[LaTeX, _coconut.typing.Optional[LaTeX]])]'})  #205 (line in Coconut source)
    def _until(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)
        """What's in a sequence, up to a rest of it that matches as a whole."""  #205 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #205 (line in Coconut source)
        if not _coconut_match_check_6:  #208 (line in Coconut source)
            if _coconut_match_args_len == 2:  #208 (line in Coconut source)
                if _coconut_match_args[1] is None:  #208 (line in Coconut source)
                    if not _coconut_match_kwargs:  #208 (line in Coconut source)
                        _coconut_match_check_6 = True  #208 (line in Coconut source)
            if _coconut_match_check_6:  #208 (line in Coconut source)

                return None  #208 (line in Coconut source)

        if not _coconut_match_check_6:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("cond" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("l" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cond")  #209 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("l")  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, TeXSeq if TYPE_CHECKING or _coconut_type(TeXSeq) is _coconut_type else _coconut_checkable(TeXSeq)):  #209 (line in Coconut source)
                    _coconut_match_set_name_cond = _coconut_match_temp_44  #209 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_45  #209 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, TeXSeq, 'TeXSeq', 2)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_match_temp_46[0]  #209 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_46[1]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_6 = True  #209 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #209 (line in Coconut source)
                        _coconut_match_check_6 = None  #209 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_45, TeXSeq, 'TeXSeq', 2, ())  #209 (line in Coconut source)
            if _coconut_match_check_6:  #209 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #209 (line in Coconut source)
                l = _coconut_match_set_name_l  #209 (line in Coconut source)
                first = _coconut_match_set_name_first  #209 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #209 (line in Coconut source)
                if not cond(l):  #209 (line in Coconut source)

                    return (first, rest)  #209 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    _coconut_match_check_6 = False  #209 (line in Coconut source)

        if not _coconut_match_check_6:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("l" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("l")  #210 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_47  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_6 = True  #210 (line in Coconut source)
            if _coconut_match_check_6:  #210 (line in Coconut source)
                l = _coconut_match_set_name_l  #210 (line in Coconut source)

                return (l, None)  #210 (line in Coconut source)



        if not _coconut_match_check_6:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _until', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #205 (line in Coconut source)




def _sequence(ls: _coconut.typing.Sequence[LaTeX]) -> LaTeX:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def _coconut_lambda_1(rest: LaTeX, first: LaTeX) -> LaTeX:  #214 (line in Coconut source)
        return _coconut_tail_call_of(TeXSeq)(first, rest)  #214 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #213 (line in Coconut source)
        lambda: {"LaTeX": lambda: LaTeX})  #214 (line in Coconut source)



    return reduce(  #213 (line in Coconut source)
        (_coconut_lambda_1), reversed(ls))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #213 (line in Coconut source)


if TYPE_CHECKING:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    def _in_arg(cond: _coconut.typing.Callable[[LaTeX], bool], func: _coconut.typing.Callable[[LaTeX], T.Any], arg: TeXArg) -> T.Any:  #218 (line in Coconut source)

        if _coconut.bool():  #220 (line in Coconut source)
            _coconut_case_arg_0 = _coconut_sentinel  #220 (line in Coconut source)
            return fmap(  #220 (line in Coconut source)
                _coconut_base_compose(tuple, (type(_coconut_case_arg_0), 0, False)), traverse(_coconut_partial(texmapM, cond, func), _coconut_case_arg_0.args))  #221 (line in Coconut source)
        _coconut_case_arg_1 = _coconut_sentinel  #223 (line in Coconut source)
        return fmap(type(_coconut_case_arg_1), texmapM(cond, func, _coconut_case_arg_1.arg))  #223 (line in Coconut source)


else:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    @_coconut_match_params('0 cond, func, arg', {"cond": '_coconut.typing.Callable[[LaTeX], bool]', "func": '_coconut.typing.Callable[[LaTeX], T.Any]', "arg": 'TeXArg', "return": 'T.Any'})  #218 (line in Coconut source)
    def _in_arg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #218 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #218 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #218 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #218 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #218 (line in Coconut source)
        if not _coconut_match_check_7:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("cond" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("arg" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cond")  #220 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #220 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("arg")  #220 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_match_temp_48  #220 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_49  #220 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_50, (MOptArg, MSymArg, MParArg)):  #220 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_50  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_7 = True  #220 (line in Coconut source)
            if _coconut_match_check_7:  #220 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #220 (line in Coconut source)
                func = _coconut_match_set_name_func  #220 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #220 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(  #220 (line in Coconut source)
                    _coconut_base_compose(tuple, (type(arg), 0, False)), traverse(_coconut_partial(texmapM, cond, func), arg.args))  #221 (line in Coconut source)

        if not _coconut_match_check_7:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("cond" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("arg" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cond")  #223 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #223 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("arg")  #223 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_match_temp_51  #223 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_52  #223 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_53  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_7 = True  #223 (line in Coconut source)
            if _coconut_match_check_7:  #223 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #223 (line in Coconut source)
                func = _coconut_match_set_name_func  #223 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #223 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(type(arg), texmapM(cond, func, arg.arg))  #223 (line in Coconut source)



        if _coconut_match_check_7 is False:  #218 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_arg', _coconut_match_args, _coconut_match_kwargs)  #218 (line in Coconut source)




__all__ = [  #226 (line in Coconut source)
    "between",  #227 (line in Coconut source)
    "Cm",  #228 (line in Coconut source)
    "CustomMeasure",  #229 (line in Coconut source)
    "Dollar",  #230 (line in Coconut source)
    "DoubleDollar",  #231 (line in Coconut source)
    "Em",  #232 (line in Coconut source)
    "Ex",  #233 (line in Coconut source)
    "FixArg",  #234 (line in Coconut source)
    "getBody",  #235 (line in Coconut source)
    "getPreamble",  #236 (line in Coconut source)
    "In",  #237 (line in Coconut source)
    "in_argument",  #238 (line in Coconut source)
    "insides",  #239 (line in Coconut source)
    "LaTeX",  #240 (line in Coconut source)
    "lookForCommand",  #241 (line in Coconut source)
    "lookForEnv",  #242 (line in Coconut source)
    "matchCommand",  #243 (line in Coconut source)
    "matchEnv",  #244 (line in Coconut source)
    "MathType",  #245 (line in Coconut source)
    "Measure",  #246 (line in Coconut source)
    "Mm",  #247 (line in Coconut source)
    "MOptArg",  #248 (line in Coconut source)
    "MParArg",  #249 (line in Coconut source)
    "MSymArg",  #250 (line in Coconut source)
    "OptArg",  #251 (line in Coconut source)
    "ParArg",  #252 (line in Coconut source)
    "Parentheses",  #253 (line in Coconut source)
    "protectString",  #254 (line in Coconut source)
    "protectText",  #255 (line in Coconut source)
    "Pt",  #256 (line in Coconut source)
    "Square",  #257 (line in Coconut source)
    "SymArg",  #258 (line in Coconut source)
    "TeXArg",  #259 (line in Coconut source)
    "TeXBraces",  #260 (line in Coconut source)
    "TeXComm",  #261 (line in Coconut source)
    "TeXComment",  #262 (line in Coconut source)
    "TeXCommS",  #263 (line in Coconut source)
    "TeXEmpty",  #264 (line in Coconut source)
    "TeXEnv",  #265 (line in Coconut source)
    "TeXLineBreak",  #266 (line in Coconut source)
    "texmap",  #267 (line in Coconut source)
    "texmapM",  #268 (line in Coconut source)
    "TeXMath",  #269 (line in Coconut source)
    "TeXRaw",  #270 (line in Coconut source)
    "TeXSeq"]  #271 (line in Coconut source)
