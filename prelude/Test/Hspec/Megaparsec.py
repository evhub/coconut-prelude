#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x344ca237

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Test/Hspec/Megaparsec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Hspec.Megaparsec (the hspec-megaparsec package): expectations about
Text.Megaparsec's parsers.

    parse(number, "", "12") `shouldParse` 12
    parse(number, "", "x") `shouldFailWith` err(0, utok("x") <> elabel("digit"))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.classes import seqM  #13 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #14 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList  #14 (line in Coconut source)
from prelude.Test.HUnit import _shown  #15 (line in Coconut source)
from prelude.Test.Hspec.Expectations import Expectation  #16 (line in Coconut source)
from prelude.Test.Hspec.Expectations import expectationFailure  #16 (line in Coconut source)
from prelude.Test.Hspec.Expectations import shouldBe  #16 (line in Coconut source)
from prelude.Text.Megaparsec.Error import ParseError  #17 (line in Coconut source)
from prelude.Text.Megaparsec.Error import ParseErrorBundle  #17 (line in Coconut source)
from prelude.Text.Megaparsec.Error import errorBundlePretty  #17 (line in Coconut source)
from prelude.Text.Megaparsec.State import State  #18 (line in Coconut source)
from prelude.Text.Megaparsec.State import PosState  #18 (line in Coconut source)
from prelude.Text.Megaparsec.State import initialState as _named_state  #19 (line in Coconut source)
from prelude.Text.Megaparsec.State import initialPosState as _named_pos_state  #19 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import *  # NOQA (re-exported)  #20 (line in Coconut source)
import prelude.Text.Megaparsec.Error.Builder as _Builder  #21 (line in Coconut source)


if TYPE_CHECKING:  #24 (line in Coconut source)
    _Parsed = _coconut.TypeAliasType("_Parsed", 'Either[ParseErrorBundle, T.Any]')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _Parsed = _coconut_type_alias('_Parsed', 'Either[ParseErrorBundle, T.Any]', _coconut.globals())  #24 (line in Coconut source)



_ok: Expectation = IO.__pure__(())  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)


def _show_bundle(bundle: ParseErrorBundle) -> str:  #30 (line in Coconut source)
    return "".join((("  " + line if line else line) + "\n" for line in errorBundlePretty(bundle).splitlines()))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_bundle)  #30 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def shouldParse(result: _Parsed, expected: T.Any) -> Expectation:  #34 (line in Coconut source)
        """
    shouldParse :: (HasCallStack, ShowErrorComponent e, Show a, Eq a, ...) => Either (ParseErrorBundle s e) a -> a -> Expectation
    """  #34 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #39 (line in Coconut source)
            bundle = _coconut.fields_of(Left)(result)[0]  #39 (line in Coconut source)
            return expectationFailure(f"expected: {_shown(expected)}\nbut parsing failed with error:\n{_show_bundle(bundle)}")  #40 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #41 (line in Coconut source)
            x = _coconut.fields_of(Right)(result)[0]  #41 (line in Coconut source)
            return shouldBe(x, expected)  #41 (line in Coconut source)


        raise _coconut.NotImplementedError  #34 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(result: _Parsed, expected: T.Any) -> None:  #34 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #34 (line in Coconut source)
            pass  #34 (line in Coconut source)
        else:  #34 (line in Coconut source)
            _coconut.match_must_be_total(result)  #34 (line in Coconut source)

else:  #34 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    @_coconut_match_params('1 result, expected', {"result": '_Parsed', "expected": 'T.Any', "return": 'Expectation'})  #37 (line in Coconut source)
    def shouldParse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)
        """
    shouldParse :: (HasCallStack, ShowErrorComponent e, Show a, Eq a, ...) => Either (ParseErrorBundle s e) a -> a -> Expectation
    """  #34 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("expected" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #39 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("expected")  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left):  #39 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                    _coconut_match_set_name_expected = _coconut_match_temp_1  #39 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #39 (line in Coconut source)
                        _coconut_match_set_name_bundle = _coconut_match_temp_2[0]  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                bundle = _coconut_match_set_name_bundle  #39 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #39 (line in Coconut source)

                return _coconut_tail_call_of(expectationFailure)(f"expected: {_shown(expected)}\nbut parsing failed with error:\n{_show_bundle(bundle)}")  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("expected" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #41 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("expected")  #41 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Right):  #41 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                    _coconut_match_set_name_expected = _coconut_match_temp_4  #41 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #41 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                x = _coconut_match_set_name_x  #41 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #41 (line in Coconut source)

                return _coconut_tail_call_of(shouldBe)(x, expected)  #41 (line in Coconut source)



        if _coconut_match_check_0 is False:  #34 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def shouldParse:', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)




if TYPE_CHECKING:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def parseSatisfies(result: _Parsed, pred: _coconut.typing.Callable[[T.Any], bool]) -> Expectation:  #44 (line in Coconut source)
        """
    parseSatisfies :: (...) => Either (ParseErrorBundle s e) a -> (a -> Bool) -> Expectation
    """  #44 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #49 (line in Coconut source)
            bundle = _coconut.fields_of(Left)(result)[0]  #49 (line in Coconut source)
            return expectationFailure(  #49 (line in Coconut source)
                "expected a parsed value to check against the predicate\nbut parsing failed with error:\n"  #50 (line in Coconut source)
                + _show_bundle(bundle))  #51 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #53 (line in Coconut source)
            x = _coconut.fields_of(Right)(result)[0]  #53 (line in Coconut source)
            return _ok if pred(x) else expectationFailure(  #53 (line in Coconut source)
                "the value did not satisfy the predicate: " + _shown(x))  #54 (line in Coconut source)


        raise _coconut.NotImplementedError  #44 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(result: _Parsed, pred: _coconut.typing.Callable[[T.Any], bool]) -> None:  #44 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #44 (line in Coconut source)
            pass  #44 (line in Coconut source)
        else:  #44 (line in Coconut source)
            _coconut.match_must_be_total(result)  #44 (line in Coconut source)

else:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    @_coconut_match_params('1 result, pred', {"result": '_Parsed', "pred": '_coconut.typing.Callable[[T.Any], bool]', "return": 'Expectation'})  #47 (line in Coconut source)
    def parseSatisfies(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """
    parseSatisfies :: (...) => Either (ParseErrorBundle s e) a -> (a -> Bool) -> Expectation
    """  #44 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        if not _coconut_match_check_1:  #49 (line in Coconut source)
            if _coconut_match_args_len == 2:  #49 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Left):  #49 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_bundle = _coconut_match_temp_7[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_1 = True  #49 (line in Coconut source)
            if _coconut_match_check_1:  #49 (line in Coconut source)
                bundle = _coconut_match_set_name_bundle  #49 (line in Coconut source)

                return _coconut_tail_call_of(expectationFailure)(  #49 (line in Coconut source)
                    "expected a parsed value to check against the predicate\nbut parsing failed with error:\n"  #50 (line in Coconut source)
                    + _show_bundle(bundle))  #51 (line in Coconut source)

        if not _coconut_match_check_1:  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pred" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #53 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pred")  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Right):  #53 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_9  #53 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #53 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_1 = True  #53 (line in Coconut source)
            if _coconut_match_check_1:  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #53 (line in Coconut source)

                if pred(x):  #53 (line in Coconut source)
                    return _ok  #53 (line in Coconut source)
                return _coconut_tail_call_of(expectationFailure)(  #53 (line in Coconut source)
                    "the value did not satisfy the predicate: " + _shown(x))  #54 (line in Coconut source)



        if _coconut_match_check_1 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def parseSatisfies:', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




if TYPE_CHECKING:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    def _should_fail(result: _Parsed) -> Expectation:  #58 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #60 (line in Coconut source)
            return _ok  #60 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #61 (line in Coconut source)
            x = _coconut.fields_of(Right)(result)[0]  #61 (line in Coconut source)
            return expectationFailure("the parser is expected to fail, but it parsed: " + _shown(x))  #61 (line in Coconut source)


        raise _coconut.NotImplementedError  #58 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(result: _Parsed) -> None:  #58 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #58 (line in Coconut source)
            pass  #58 (line in Coconut source)
        else:  #58 (line in Coconut source)
            _coconut.match_must_be_total(result)  #58 (line in Coconut source)

else:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": '_Parsed', "return": 'Expectation'})  #59 (line in Coconut source)
    def _should_fail(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #58 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
        if not _coconut_match_check_2:  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Left):  #60 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Left, 'Left', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_2 = True  #60 (line in Coconut source)
            if _coconut_match_check_2:  #60 (line in Coconut source)

                return _ok  #60 (line in Coconut source)

        if not _coconut_match_check_2:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Right):  #61 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Right, 'Right', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[0]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_2 = True  #61 (line in Coconut source)
            if _coconut_match_check_2:  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)

                return _coconut_tail_call_of(expectationFailure)("the parser is expected to fail, but it parsed: " + _shown(x))  #61 (line in Coconut source)



        if _coconut_match_check_2 is False:  #58 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _should_fail:', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)




if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def _should_succeed(result: _Parsed) -> Expectation:  #64 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #66 (line in Coconut source)
            bundle = _coconut.fields_of(Left)(result)[0]  #66 (line in Coconut source)
            return expectationFailure(  #66 (line in Coconut source)
                "the parser is expected to succeed, but it failed with:\n" + _show_bundle(bundle))  #67 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #69 (line in Coconut source)
            return _ok  #69 (line in Coconut source)


        raise _coconut.NotImplementedError  #64 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(result: _Parsed) -> None:  #64 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #64 (line in Coconut source)
            pass  #64 (line in Coconut source)
        else:  #64 (line in Coconut source)
            _coconut.match_must_be_total(result)  #64 (line in Coconut source)

else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": '_Parsed', "return": 'Expectation'})  #65 (line in Coconut source)
    def _should_succeed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        if not _coconut_match_check_3:  #66 (line in Coconut source)
            if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Left):  #66 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Left, 'Left', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #66 (line in Coconut source)
                        _coconut_match_set_name_bundle = _coconut_match_temp_16[0]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_3 = True  #66 (line in Coconut source)
            if _coconut_match_check_3:  #66 (line in Coconut source)
                bundle = _coconut_match_set_name_bundle  #66 (line in Coconut source)

                return _coconut_tail_call_of(expectationFailure)(  #66 (line in Coconut source)
                    "the parser is expected to succeed, but it failed with:\n" + _show_bundle(bundle))  #67 (line in Coconut source)

        if not _coconut_match_check_3:  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Right):  #69 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Right, 'Right', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_3 = True  #69 (line in Coconut source)
            if _coconut_match_check_3:  #69 (line in Coconut source)

                return _ok  #69 (line in Coconut source)



        if _coconut_match_check_3 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _should_succeed:', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




@_coconut_tco  #72 (line in Coconut source)
def shouldFailOn(parser: _coconut.typing.Callable[[T.Any], _Parsed], inp: T.Any) -> Expectation:  #72 (line in Coconut source)
    """
    shouldFailOn :: (HasCallStack, Show a) => (s -> Either (ParseErrorBundle s e) a) -> s -> Expectation
    -- e.g. parse$(number, "") `shouldFailOn` "x"
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(_should_fail)(parser(inp))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldFailOn)  #72 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def shouldSucceedOn(parser: _coconut.typing.Callable[[T.Any], _Parsed], inp: T.Any) -> Expectation:  #80 (line in Coconut source)
    """
    shouldSucceedOn :: (...) => (s -> Either (ParseErrorBundle s e) a) -> s -> Expectation
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(_should_succeed)(parser(inp))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldSucceedOn)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def shouldFailWith(result: _Parsed, error: ParseError) -> Expectation:  #87 (line in Coconut source)
    """
    shouldFailWith :: (...) => Either (ParseErrorBundle s e) a -> ParseError s e -> Expectation
    -- (make the ParseError with err or errFancy)
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(shouldFailWithM)(result, [error,])  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldFailWith)  #87 (line in Coconut source)


if TYPE_CHECKING:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def shouldFailWithM(result: _Parsed, errors: _coconut.typing.Iterable[ParseError]) -> Expectation:  #95 (line in Coconut source)
        """
    shouldFailWithM :: (...) => Either (ParseErrorBundle s e) a -> [ParseError s e] -> Expectation
    -- shouldFailWith, but for a parser with withRecovery that fails several times
    """  #95 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #101 (line in Coconut source)
            bundle = _coconut.fields_of(Left)(result)[0]  #101 (line in Coconut source)
            return _same_errors(bundle, fromList(list(errors)))  #101 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #102 (line in Coconut source)
            x = _coconut.fields_of(Right)(result)[0]  #102 (line in Coconut source)
            return expectationFailure("the parser is expected to fail, but it parsed: " + _shown(x))  #102 (line in Coconut source)


        raise _coconut.NotImplementedError  #95 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(result: _Parsed, errors: _coconut.typing.Iterable[ParseError]) -> None:  #95 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #95 (line in Coconut source)
            pass  #95 (line in Coconut source)
        else:  #95 (line in Coconut source)
            _coconut.match_must_be_total(result)  #95 (line in Coconut source)

else:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    @_coconut_match_params('1 result, errors', {"result": '_Parsed', "errors": '_coconut.typing.Iterable[ParseError]', "return": 'Expectation'})  #99 (line in Coconut source)
    def shouldFailWithM(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)
        """
    shouldFailWithM :: (...) => Either (ParseErrorBundle s e) a -> [ParseError s e] -> Expectation
    -- shouldFailWith, but for a parser with withRecovery that fails several times
    """  #95 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #95 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #95 (line in Coconut source)
        if not _coconut_match_check_4:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("errors" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #101 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("errors")  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Left):  #101 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Left, 'Left', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    _coconut_match_set_name_errors = _coconut_match_temp_20  #101 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_bundle = _coconut_match_temp_21[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_4 = True  #101 (line in Coconut source)
            if _coconut_match_check_4:  #101 (line in Coconut source)
                bundle = _coconut_match_set_name_bundle  #101 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #101 (line in Coconut source)

                return _coconut_tail_call_of(_same_errors)(bundle, fromList(list(errors)))  #101 (line in Coconut source)

        if not _coconut_match_check_4:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 2:  #102 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Right):  #102 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Right, 'Right', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_4 = True  #102 (line in Coconut source)
            if _coconut_match_check_4:  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)

                return _coconut_tail_call_of(expectationFailure)("the parser is expected to fail, but it parsed: " + _shown(x))  #102 (line in Coconut source)



        if _coconut_match_check_4 is False:  #95 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def shouldFailWithM:', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)




@_coconut_tco  #105 (line in Coconut source)
def _same_errors(bundle: ParseErrorBundle, errors: NonEmpty[ParseError]) -> Expectation:  #105 (line in Coconut source)
    if bundle.bundleErrors == errors:  #106 (line in Coconut source)
        return _ok  #106 (line in Coconut source)
    return _coconut_tail_call_of(expectationFailure)(  #106 (line in Coconut source)
        "the parser is expected to fail with:\n"  #107 (line in Coconut source)
        + _show_bundle(bundle._replace(bundleErrors=errors))  #108 (line in Coconut source)
        + "but it failed with:\n"  #109 (line in Coconut source)
        + _show_bundle(bundle))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_errors)  #105 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def _check_unconsumed(expected: T.Any, actual: T.Any) -> Expectation:  #114 (line in Coconut source)
    if expected == actual:  #115 (line in Coconut source)
        return _ok  #115 (line in Coconut source)
    return _coconut_tail_call_of(expectationFailure)(  #115 (line in Coconut source)
        f"the parser is expected to leave unconsumed input: {_shown(expected)}\nbut it left this: {_shown(actual)}")  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_unconsumed)  #114 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def failsLeaving(result: (_coconut.typing.Tuple[State, _Parsed]), rest: T.Any) -> Expectation:  #120 (line in Coconut source)
    """
    failsLeaving :: (HasCallStack, Show a, Eq s, Show s) => (State s e, Either (ParseErrorBundle s e) a) -> s -> Expectation
    -- e.g. runParser_(p, initialState("abd")) `failsLeaving` "d"
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_should_fail(result[1]), _check_unconsumed(rest, result[0].stateInput))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failsLeaving)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def succeedsLeaving(result: (_coconut.typing.Tuple[State, _Parsed]), rest: T.Any) -> Expectation:  #128 (line in Coconut source)
    """
    succeedsLeaving :: (...) => (State s e, Either (ParseErrorBundle s e) a) -> s -> Expectation
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_should_succeed(result[1]), _check_unconsumed(rest, result[0].stateInput))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(succeedsLeaving)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def initialState(inp: T.Any) -> State:  #135 (line in Coconut source)
    """
    initialState :: s -> State s e
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_named_state)("", inp)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialState)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def initialPosState(inp: T.Any) -> PosState:  #142 (line in Coconut source)
    """
    initialPosState :: s -> PosState s
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_named_pos_state)("", inp)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialPosState)  #142 (line in Coconut source)


__all__ = [  #149 (line in Coconut source)
    "shouldParse",  #150 (line in Coconut source)
    "parseSatisfies",  #151 (line in Coconut source)
    "shouldSucceedOn",  #152 (line in Coconut source)
    "shouldFailOn",  #153 (line in Coconut source)
    "shouldFailWith",  #154 (line in Coconut source)
    "shouldFailWithM",  #155 (line in Coconut source)
    "failsLeaving",  #156 (line in Coconut source)
    "succeedsLeaving",  #157 (line in Coconut source)
    "initialState",  #158 (line in Coconut source)
    "initialPosState"]  #159 (line in Coconut source)
__all__.extend(_Builder.__all__)  # NOQA (re-exported; pyright reads this form)  #161 (line in Coconut source)
