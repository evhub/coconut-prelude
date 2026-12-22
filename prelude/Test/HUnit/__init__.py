#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbbdd5807

# Compiled with Coconut version 3.4.0-post_dev20
# This file was compiled from ../../../prelude-source/Test/HUnit/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.HUnit (the HUnit package): unit tests as values.

    tests = TestList([
        TestLabel("addition", 1 + 1 ~?= 2),
        TestLabel("reading", TestCase(readFile("x") `bind` (s => s @?= "hello"))),
    ])
    runTestTT(tests)    # Cases: 2  Tried: 2  Errors: 0  Failures: 0

An Assertion is an IO action that raises an HUnitFailure (which is an
AssertionError, so that these work inside pytest and unittest too) if it fails.

HUnit's (~:) can't be a custom operator, since those can't have colons, so it's
label: label("name", t) makes a Test out of t, as test does, and names it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import sys as _sys  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)
import collections.abc as _abc  #19 (line in Coconut source)

from prelude.base.classes import asTypeOf  #21 (line in Coconut source)
from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.show import show  #23 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #25 (line in Coconut source)
from prelude.Control.Exception import throwIO  #25 (line in Coconut source)
from prelude.Control.Exception import try_  #25 (line in Coconut source)
from prelude.Data.Foldable import foldlM  #26 (line in Coconut source)
from prelude.Data.Foldable import mapM_  #26 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #27 (line in Coconut source)
from prelude.System.Exit import exitFailure  #28 (line in Coconut source)
from prelude.System.Exit import exitSuccess  #28 (line in Coconut source)


class _coconut_union_FailureReason(_coconut.union_base):  #31 (line in Coconut source)
    """
    data FailureReason = Reason String | ExpectedButGot (Maybe String) String String
    """  #34 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Reason], _coconut.typing.Type[ExpectedButGot]], ...]]'  #31 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FailureReason]]'  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_union_variants = ('Reason', 'ExpectedButGot')  #31 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FailureReason'))(_coconut_union_FailureReason)  #31 (line in Coconut source)
class Reason(_coconut_union_FailureReason, _coconut.typing.NamedTuple("Reason", [("message", 'str')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('message',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        message: str  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #35 (line in Coconut source)
class ExpectedButGot(_coconut_union_FailureReason, _coconut.typing.NamedTuple("ExpectedButGot", [("preface", 'Maybe[str]'), ("expected", 'str'), ("actual", 'str')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('preface', 'expected', 'actual')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        preface: Maybe[str]  #36 (line in Coconut source)
        expected: str  #36 (line in Coconut source)
        actual: str  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (preface, expected, actual,) = _coconut.data_field_getters(3)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('preface', 'expected', 'actual'))  #36 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    FailureReason = Reason | ExpectedButGot  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_FailureReason.__union_variants__ = (Reason, ExpectedButGot)  #31 (line in Coconut source)
    _coconut_union_FailureReason.__union__ = _coconut_union_FailureReason  #31 (line in Coconut source)
    FailureReason = _coconut_union_FailureReason  #31 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    def formatFailureReason(reason: FailureReason) -> str:  #39 (line in Coconut source)
        """
    formatFailureReason :: FailureReason -> String
    """  #39 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #39 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(reason: FailureReason) -> None:  #39 (line in Coconut source)
        if _coconut.isinstance(reason, Reason) or _coconut.isinstance(reason, ExpectedButGot):  #39 (line in Coconut source)
            pass  #39 (line in Coconut source)
        else:  #39 (line in Coconut source)
            _coconut.match_must_be_total(reason)  #39 (line in Coconut source)

else:  #39 (line in Coconut source)
    @_coconut_match_params('1 reason', {"reason": 'FailureReason', "return": 'str'})  #39 (line in Coconut source)
    def formatFailureReason(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)
        """
    formatFailureReason :: FailureReason -> String
    """  #39 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #39 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)

        if TYPE_CHECKING:  #39 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #39 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #44 (line in Coconut source)
                msg = _coconut_sentinel  #44 (line in Coconut source)
            if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Reason):  #44 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Reason and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Reason, 'Reason', 1)  #44 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #44 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_1[0]  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #44 (line in Coconut source)

                return msg  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
                _coconut_match_set_name_preface = _coconut_sentinel  #45 (line in Coconut source)
                _coconut_match_set_name_expected = _coconut_sentinel  #45 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_sentinel  #45 (line in Coconut source)
                preface = _coconut_sentinel  #45 (line in Coconut source)
                expected = _coconut_sentinel  #45 (line in Coconut source)
                actual = _coconut_sentinel  #45 (line in Coconut source)
            if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ExpectedButGot):  #45 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is ExpectedButGot and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, ExpectedButGot, 'ExpectedButGot', 3)  #45 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #45 (line in Coconut source)
                        _coconut_match_set_name_preface = _coconut_match_temp_3[0]  #45 (line in Coconut source)
                        _coconut_match_set_name_expected = _coconut_match_temp_3[1]  #45 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_3[2]  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                preface = _coconut_match_set_name_preface  #45 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #45 (line in Coconut source)
                actual = _coconut_match_set_name_actual  #45 (line in Coconut source)

                return "\n".join([x for x in preface if x] + ["expected: {_coconut_format_0}".format(_coconut_format_0=(expected)), " but got: {_coconut_format_0}".format(_coconut_format_0=(actual))])  #46 (line in Coconut source)



        if _coconut_match_check_0 is False:  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formatFailureReason:', _coconut_match_args)  #39 (line in Coconut source)




class HUnitFailure(AssertionError):  #49 (line in Coconut source)
    """
    data HUnitFailure = HUnitFailure (Maybe SrcLoc) FailureReason
    -- location is where the assertion was made, for those that say (as
    --  Test.Hspec's do)
    """  #54 (line in Coconut source)

    def __init__(self, reason: FailureReason, location: Maybe[SrcLoc]=nothing) -> None:  #56 (line in Coconut source)
        super().__init__(formatFailureReason(reason))  #57 (line in Coconut source)
        self.reason = reason  # NOQA (setting an attribute of a new exception)  #58 (line in Coconut source)
        self.location = location  # NOQA (setting an attribute of a new exception)  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (setting an attribute of a new exception)  #59 (line in Coconut source)

if TYPE_CHECKING:  #62 (line in Coconut source)
    Assertion: _coconut.typing.TypeAlias = 'IO[Unit]'  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    Assertion = _coconut_type_alias('Assertion', 'IO[Unit]', _coconut.globals())  #62 (line in Coconut source)



# Assertions:


@_coconut_tco  #68 (line in Coconut source)
def assertFailure(msg: str) -> IO[T.Any]:  #68 (line in Coconut source)
    """
    assertFailure :: String -> IO a
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _fail(msg))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertFailure)  #68 (line in Coconut source)


def _fail(msg: str) -> T.NoReturn:  #75 (line in Coconut source)
    raise HUnitFailure(Reason(msg))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #75 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def assertBool(msg: str, cond: bool) -> Assertion:  #79 (line in Coconut source)
    """
    assertBool :: String -> Bool -> Assertion
    -- fails with msg if cond is False
    """  #83 (line in Coconut source)
    if cond:  #84 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #84 (line in Coconut source)
    return _coconut_tail_call_of(assertFailure)(msg)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertBool)  #79 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def assertString(msg: str) -> Assertion:  #87 (line in Coconut source)
    """
    assertString :: String -> Assertion
    -- fails with msg if it isn't empty
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(assertBool)(msg, msg == "")  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertString)  #87 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def assertEqual(preface: str, expected: T.Any, actual: T.Any) -> Assertion:  #95 (line in Coconut source)
    """
    assertEqual :: (Eq a, Show a) => String -> a -> a -> Assertion
    """  #98 (line in Coconut source)
    if actual == expected:  #99 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #99 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _raise(HUnitFailure(ExpectedButGot(Just(preface), _shown(expected), _shown(actual)))))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertEqual)  #95 (line in Coconut source)


def _raise(exc: BaseException) -> T.NoReturn:  #104 (line in Coconut source)
    raise exc  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #104 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _shown(x: T.Any) -> str:  #108 (line in Coconut source)
    _coconut_where_shown_0 = safe_call(show, x)  #110 (line in Coconut source)


    return _coconut_tail_call_of(T.cast)(str, repr(x) if _coconut_where_shown_0.error else _coconut_where_shown_0.result)  #109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #108 (line in Coconut source)


if TYPE_CHECKING:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def assertionPredicate(cond: T.Any) -> IO[bool]:  #113 (line in Coconut source)
        """
    assertionPredicate :: AssertionPredicable t => t -> IO Bool
    """  #113 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    @_coconut_match_params('0 cond', {"cond": 'T.Any', "return": 'IO[bool]'})  #116 (line in Coconut source)
    def assertionPredicate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
        """
    assertionPredicate :: AssertionPredicable t => t -> IO Bool
    """  #113 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        if TYPE_CHECKING:  #113 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #113 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #113 (line in Coconut source)
        if not _coconut_match_check_1:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_sentinel  #118 (line in Coconut source)
                cond = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cond" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cond")  #118 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, IO):  #118 (line in Coconut source)
                    _coconut_match_set_name_cond = _coconut_match_temp_4  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #118 (line in Coconut source)

                return _coconut_tail_call_of((bind))(cond, assertionPredicate)  #118 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #119 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_sentinel  #119 (line in Coconut source)
                cond = _coconut_sentinel  #119 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cond" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cond")  #119 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_match_temp_5  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #119 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(pure(bool(cond)), _none)  #119 (line in Coconut source)



        if _coconut_match_check_1 is False:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def assertionPredicate:', _coconut_match_args)  #113 (line in Coconut source)




_none: IO[T.Any] = IO(lambda: None)  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def assert_(t: T.Any) -> Assertion:  #125 (line in Coconut source)
        """
    assert :: Assertable t => t -> Assertion
    -- t can be (), a bool, a message (which passes if it's empty), a list of
    --  those, or an action that gives one of them
    """  #125 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'Assertion'})  #130 (line in Coconut source)
    def assert_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """
    assert :: Assertable t => t -> Assertion
    -- t can be (), a bool, a message (which passes if it's empty), a list of
    --  those, or an action that gives one of them
    """  #125 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        if TYPE_CHECKING:  #125 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #125 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #125 (line in Coconut source)
        if not _coconut_match_check_2:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #132 (line in Coconut source)
                t = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #132 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, str):  #132 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_6  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_2 = True  #132 (line in Coconut source)
            if _coconut_match_check_2:  #132 (line in Coconut source)
                t = _coconut_match_set_name_t  #132 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(assertString(t), _none)  #132 (line in Coconut source)

        if not _coconut_match_check_2:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #133 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 0):  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_2 = True  #133 (line in Coconut source)
            if _coconut_match_check_2:  #133 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #133 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def assert_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #133 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(pure(()), _none)  #133 (line in Coconut source)

        if not _coconut_match_check_2:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #134 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #134 (line in Coconut source)
                t = _coconut_sentinel  #134 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #134 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, IO):  #134 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_8  #134 (line in Coconut source)
                    if not _coconut_match_kwargs:  #134 (line in Coconut source)
                        _coconut_match_check_2 = True  #134 (line in Coconut source)
            if _coconut_match_check_2:  #134 (line in Coconut source)
                t = _coconut_match_set_name_t  #134 (line in Coconut source)

                return _coconut_tail_call_of((bind))(t, assert_)  #134 (line in Coconut source)

        if not _coconut_match_check_2:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #135 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #135 (line in Coconut source)
                t = _coconut_sentinel  #135 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #135 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, list):  #135 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_9  #135 (line in Coconut source)
                    if not _coconut_match_kwargs:  #135 (line in Coconut source)
                        _coconut_match_check_2 = True  #135 (line in Coconut source)
            if _coconut_match_check_2:  #135 (line in Coconut source)
                t = _coconut_match_set_name_t  #135 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(mapM_(assert_, t), _none)  #135 (line in Coconut source)

        if not _coconut_match_check_2:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #136 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #136 (line in Coconut source)
                t = _coconut_sentinel  #136 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #136 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_10  #136 (line in Coconut source)
                if not _coconut_match_kwargs:  #136 (line in Coconut source)
                    _coconut_match_check_2 = True  #136 (line in Coconut source)
            if _coconut_match_check_2:  #136 (line in Coconut source)
                t = _coconut_match_set_name_t  #136 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(assertBool("", bool(t)), _none)  #136 (line in Coconut source)


# Tests:



        if _coconut_match_check_2 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def assert_:', _coconut_match_args)  #125 (line in Coconut source)




class _coconut_union_Test(_coconut.union_base):  #142 (line in Coconut source)
    """
    data Test = TestCase Assertion | TestList [Test] | TestLabel String Test
    """  #145 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    if TYPE_CHECKING:  #142 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TestCase], _coconut.typing.Type[TestList], _coconut.typing.Type[TestLabel]], ...]]'  #142 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Test]]'  #142 (line in Coconut source)
    else:  #142 (line in Coconut source)
        _coconut_union_variants = ('TestCase', 'TestList', 'TestLabel')  #142 (line in Coconut source)
    __test__ = False  #151 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #142 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Test'))(_coconut_union_Test)  #142 (line in Coconut source)
class TestCase(_coconut_union_Test, _coconut.typing.NamedTuple("TestCase", [("assertion", 'Assertion')]), _coconut.union_variant):  #146 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('assertion',)  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        assertion: Assertion  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (assertion,) = _coconut.data_field_getters(1)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('assertion',))  #146 (line in Coconut source)
class TestList(_coconut_union_Test, _coconut.typing.NamedTuple("TestList", [("tests", 'T.List[Test]')]), _coconut.union_variant):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('tests',)  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        tests: T.List[Test]  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests,) = _coconut.data_field_getters(1)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests',))  #147 (line in Coconut source)
class TestLabel(_coconut_union_Test, _coconut.typing.NamedTuple("TestLabel", [("name", 'str'), ("test", 'Test')]), _coconut.union_variant):  #148 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('name', 'test')  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        name: str  #148 (line in Coconut source)
        test: Test  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, test,) = _coconut.data_field_getters(2)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'test'))  #148 (line in Coconut source)
if TYPE_CHECKING:  #142 (line in Coconut source)
    Test = TestCase | TestList | TestLabel  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    _coconut_union_Test.__union_variants__ = (TestCase, TestList, TestLabel)  #142 (line in Coconut source)
    _coconut_union_Test.__union__ = _coconut_union_Test  #142 (line in Coconut source)
    Test = _coconut_union_Test  #142 (line in Coconut source)

if TYPE_CHECKING:  #154 (line in Coconut source)
    def test(t: T.Any) -> Test:  #154 (line in Coconut source)
        """
    test :: Testable t => t -> Test
    -- a Test from a Test, an assertion, or a list of them
    """  #154 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'Test'})  #154 (line in Coconut source)
    def test(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
        """
    test :: Testable t => t -> Test
    -- a Test from a Test, an assertion, or a list of them
    """  #154 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #154 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

        if TYPE_CHECKING:  #154 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #154 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #154 (line in Coconut source)
        if not _coconut_match_check_3:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #160 (line in Coconut source)
                t = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #160 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, Test):  #160 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_11  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_3 = True  #160 (line in Coconut source)
            if _coconut_match_check_3:  #160 (line in Coconut source)
                t = _coconut_match_set_name_t  #160 (line in Coconut source)

                return t  #160 (line in Coconut source)

        if not _coconut_match_check_3:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #161 (line in Coconut source)
                t = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #161 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, _abc.Iterable):  #161 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_12  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_3 = True  #161 (line in Coconut source)
            if _coconut_match_check_3:  #161 (line in Coconut source)
                t = _coconut_match_set_name_t  #161 (line in Coconut source)
                if not (isinstance)(t, (str, tuple)):  #161 (line in Coconut source)

                    return TestList(list(map(test, t)))  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    _coconut_match_check_3 = False  #161 (line in Coconut source)

        if not _coconut_match_check_3:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #162 (line in Coconut source)
                t = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #162 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_13  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_3 = True  #162 (line in Coconut source)
            if _coconut_match_check_3:  #162 (line in Coconut source)
                t = _coconut_match_set_name_t  #162 (line in Coconut source)

                return TestCase(assert_(t))  #162 (line in Coconut source)



        if _coconut_match_check_3 is False:  #154 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def test:', _coconut_match_args)  #154 (line in Coconut source)




def label(name: str, t: T.Any) -> Test:  #165 (line in Coconut source)
    """
    (~:) :: Testable t => String -> t -> Test
    """  #168 (line in Coconut source)
    return TestLabel(name, test(t))  #169 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #165 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _coconut_op_U40_U3d_U3f(expected: T.Any, actual: T.Any) -> Assertion:  #180 (line in Coconut source)
    """
    (@=?) :: (Eq a, Show a) => a -> a -> Assertion
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(assertEqual)("", expected, actual)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3d_U3f)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _coconut_op_U40_U3f_U3d(actual: T.Any, expected: T.Any) -> Assertion:  #187 (line in Coconut source)
    """
    (@?=) :: (Eq a, Show a) => a -> a -> Assertion
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(assertEqual)("", expected, actual)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3f_U3d)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _coconut_op_U40_U3f(cond: T.Any, msg: str) -> Assertion:  #194 (line in Coconut source)
    """
    (@?) :: AssertionPredicable t => t -> String -> Assertion
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of((bind))(assertionPredicate(cond), _coconut_partial(assertBool, msg))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3f)  #194 (line in Coconut source)


def _coconut_op_U7e_U3d_U3f(expected: T.Any, actual: T.Any) -> Test:  #201 (line in Coconut source)
    """
    (~=?) :: (Eq a, Show a) => a -> a -> Test
    """  #204 (line in Coconut source)
    return TestCase(assertEqual("", expected, actual))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3d_U3f)  #201 (line in Coconut source)


def _coconut_op_U7e_U3f_U3d(actual: T.Any, expected: T.Any) -> Test:  #208 (line in Coconut source)
    """
    (~?=) :: (Eq a, Show a) => a -> a -> Test
    """  #211 (line in Coconut source)
    return TestCase(assertEqual("", expected, actual))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3f_U3d)  #208 (line in Coconut source)


def _coconut_op_U7e_U3f(cond: T.Any, msg: str) -> Test:  #215 (line in Coconut source)
    """
    (~?) :: AssertionPredicable t => t -> String -> Test
    """  #218 (line in Coconut source)
    return TestCase((_coconut_op_U40_U3f)(cond, msg))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3f)  #215 (line in Coconut source)


if TYPE_CHECKING:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def testCaseCount(t: Test) -> int:  #222 (line in Coconut source)
        """
    testCaseCount :: Test -> Int
    """  #222 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #222 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(t: Test) -> None:  #222 (line in Coconut source)
        if _coconut.isinstance(t, TestCase) or _coconut.isinstance(t, TestList) or _coconut.isinstance(t, TestLabel):  #222 (line in Coconut source)
            pass  #222 (line in Coconut source)
        else:  #222 (line in Coconut source)
            _coconut.match_must_be_total(t)  #222 (line in Coconut source)

else:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'Test', "return": 'int'})  #225 (line in Coconut source)
    def testCaseCount(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)
        """
    testCaseCount :: Test -> Int
    """  #222 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #222 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #222 (line in Coconut source)
        while True:  #222 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #222 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

            if TYPE_CHECKING:  #222 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #222 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
            if not _coconut_match_check_4:  #227 (line in Coconut source)
                if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #227 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, TestCase):  #227 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is TestCase and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, TestCase, 'TestCase', 1)  #227 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #227 (line in Coconut source)
                            if not _coconut_match_kwargs:  #227 (line in Coconut source)
                                _coconut_match_check_4 = True  #227 (line in Coconut source)
                if _coconut_match_check_4:  #227 (line in Coconut source)

                    return 1  #227 (line in Coconut source)

            if not _coconut_match_check_4:  #228 (line in Coconut source)
                if TYPE_CHECKING:  #228 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #228 (line in Coconut source)
                    _coconut_match_set_name_ts = _coconut_sentinel  #228 (line in Coconut source)
                    ts = _coconut_sentinel  #228 (line in Coconut source)
                if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #228 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, TestList):  #228 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is TestList and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, TestList, 'TestList', 1)  #228 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #228 (line in Coconut source)
                            _coconut_match_set_name_ts = _coconut_match_temp_17[0]  #228 (line in Coconut source)
                            if not _coconut_match_kwargs:  #228 (line in Coconut source)
                                _coconut_match_check_4 = True  #228 (line in Coconut source)
                if _coconut_match_check_4:  #228 (line in Coconut source)
                    ts = _coconut_match_set_name_ts  #228 (line in Coconut source)

                    return sum(map(testCaseCount, ts))  #228 (line in Coconut source)

            if not _coconut_match_check_4:  #229 (line in Coconut source)
                if TYPE_CHECKING:  #229 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #229 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #229 (line in Coconut source)
                    t = _coconut_sentinel  #229 (line in Coconut source)
                if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #229 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, TestLabel):  #229 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is TestLabel and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, TestLabel, 'TestLabel', 2)  #229 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #229 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_19[1]  #229 (line in Coconut source)
                            if not _coconut_match_kwargs:  #229 (line in Coconut source)
                                _coconut_match_check_4 = True  #229 (line in Coconut source)
                if _coconut_match_check_4:  #229 (line in Coconut source)
                    t = _coconut_match_set_name_t  #229 (line in Coconut source)

                    try:  #229 (line in Coconut source)
                        _coconut_tre_check_0 = testCaseCount is _coconut_recursive_func_0  #229 (line in Coconut source)
                    except _coconut.NameError:  #229 (line in Coconut source)
                        _coconut_tre_check_0 = False  #229 (line in Coconut source)
                    if _coconut_tre_check_0:  #229 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(t)  #229 (line in Coconut source)
                        continue  #229 (line in Coconut source)
                    else:  #229 (line in Coconut source)
                        return _coconut_tail_call_of(testCaseCount)(t)  #229 (line in Coconut source)




            if _coconut_match_check_4 is False:  #222 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def testCaseCount:', _coconut_match_args)  #222 (line in Coconut source)
            return None  #222 (line in Coconut source)

    _coconut_recursive_func_0 = testCaseCount  #222 (line in Coconut source)



class _coconut_union_Node(_coconut.union_base):  #232 (line in Coconut source)
    """
    data Node = ListItem Int | Label String
    -- a step of the way to a test case
    """  #236 (line in Coconut source)
    __slots__ = ()  #232 (line in Coconut source)
    if TYPE_CHECKING:  #232 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ListItem], _coconut.typing.Type[Label]], ...]]'  #232 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Node]]'  #232 (line in Coconut source)
    else:  #232 (line in Coconut source)
        _coconut_union_variants = ('ListItem', 'Label')  #232 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Node'))(_coconut_union_Node)  #232 (line in Coconut source)
class ListItem(_coconut_union_Node, _coconut.typing.NamedTuple("ListItem", [("index", 'int')]), _coconut.union_variant):  #237 (line in Coconut source)
    __slots__ = ()  #237 (line in Coconut source)
    _coconut_is_data = True  #237 (line in Coconut source)
    __match_args__ = ('index',)  #237 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #237 (line in Coconut source)
    def __eq__(self, other):  #237 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #237 (line in Coconut source)
    def __hash__(self):  #237 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #237 (line in Coconut source)
    if not TYPE_CHECKING:  #237 (line in Coconut source)
        index: int  #237 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #237 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #237 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #237 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #237 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #237 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #237 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #237 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #237 (line in Coconut source)
class Label(_coconut_union_Node, _coconut.typing.NamedTuple("Label", [("name", 'str')]), _coconut.union_variant):  #238 (line in Coconut source)
    __slots__ = ()  #238 (line in Coconut source)
    _coconut_is_data = True  #238 (line in Coconut source)
    __match_args__ = ('name',)  #238 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #238 (line in Coconut source)
    def __eq__(self, other):  #238 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #238 (line in Coconut source)
    def __hash__(self):  #238 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #238 (line in Coconut source)
    if not TYPE_CHECKING:  #238 (line in Coconut source)
        name: str  #238 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #238 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #238 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #238 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #238 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #238 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #238 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #238 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #238 (line in Coconut source)


# (the innermost step comes first)
if TYPE_CHECKING:  #232 (line in Coconut source)
    Node = ListItem | Label  #232 (line in Coconut source)
else:  #232 (line in Coconut source)
    _coconut_union_Node.__union_variants__ = (ListItem, Label)  #232 (line in Coconut source)
    _coconut_union_Node.__union__ = _coconut_union_Node  #232 (line in Coconut source)
    Node = _coconut_union_Node  #232 (line in Coconut source)

if TYPE_CHECKING:  #242 (line in Coconut source)
    Path: _coconut.typing.TypeAlias = 'T.Tuple[Node, ...]'  #242 (line in Coconut source)
else:  #242 (line in Coconut source)
    Path = _coconut_type_alias('Path', 'T.Tuple[Node, ...]', _coconut.globals())  #242 (line in Coconut source)



def testCasePaths(t: Test) -> T.List[Path]:  #245 (line in Coconut source)
    """
    testCasePaths :: Test -> [Path]
    """  #248 (line in Coconut source)
    return [path for path, _ in _cases((), t)]  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testCasePaths)  #245 (line in Coconut source)


if TYPE_CHECKING:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    def _cases(path: Path, t: Test) -> T.List[(_coconut.typing.Tuple[Path, Assertion])]:  #252 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #252 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(path: Path, t: Test) -> None:  #252 (line in Coconut source)
        if _coconut.isinstance(t, TestCase) or _coconut.isinstance(t, TestLabel) or _coconut.isinstance(t, TestList):  #252 (line in Coconut source)
            pass  #252 (line in Coconut source)
        else:  #252 (line in Coconut source)
            _coconut.match_must_be_total(t)  #252 (line in Coconut source)

else:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    @_coconut_match_params('2 path, t', {"path": 'Path', "t": 'Test', "return": 'T.List[(_coconut.typing.Tuple[Path, Assertion])]'})  # (the test cases in a test, with their paths)  #253 (line in Coconut source)
    def _cases(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #252 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #252 (line in Coconut source)
        while True:  #252 (line in Coconut source)
            _coconut_match_check_5 = False  # type: _coconut.bool  #252 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #252 (line in Coconut source)

            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #252 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #252 (line in Coconut source)
            if not _coconut_match_check_5:  #255 (line in Coconut source)
                if TYPE_CHECKING:  #255 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #255 (line in Coconut source)
                    _coconut_match_set_name_assertion = _coconut_sentinel  #255 (line in Coconut source)
                    path = _coconut_sentinel  #255 (line in Coconut source)
                    assertion = _coconut_sentinel  #255 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #255 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #255 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1]  #255 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, TestCase):  #255 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is TestCase and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, TestCase, 'TestCase', 1)  #255 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #255 (line in Coconut source)
                            _coconut_match_set_name_assertion = _coconut_match_temp_21[0]  #255 (line in Coconut source)
                            if not _coconut_match_kwargs:  #255 (line in Coconut source)
                                _coconut_match_check_5 = True  #255 (line in Coconut source)
                if _coconut_match_check_5:  #255 (line in Coconut source)
                    path = _coconut_match_set_name_path  #255 (line in Coconut source)
                    assertion = _coconut_match_set_name_assertion  #255 (line in Coconut source)

                    return [(path, assertion),]  #255 (line in Coconut source)

            if not _coconut_match_check_5:  #256 (line in Coconut source)
                if TYPE_CHECKING:  #256 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #256 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #256 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #256 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #256 (line in Coconut source)
                    path = _coconut_sentinel  #256 (line in Coconut source)
                    name = _coconut_sentinel  #256 (line in Coconut source)
                    t = _coconut_sentinel  #256 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #256 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #256 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #256 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, TestLabel):  #256 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is TestLabel and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, TestLabel, 'TestLabel', 2)  #256 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #256 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_23[0]  #256 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_23[1]  #256 (line in Coconut source)
                            if not _coconut_match_kwargs:  #256 (line in Coconut source)
                                _coconut_match_check_5 = True  #256 (line in Coconut source)
                if _coconut_match_check_5:  #256 (line in Coconut source)
                    path = _coconut_match_set_name_path  #256 (line in Coconut source)
                    name = _coconut_match_set_name_name  #256 (line in Coconut source)
                    t = _coconut_match_set_name_t  #256 (line in Coconut source)

                    try:  #256 (line in Coconut source)
                        _coconut_tre_check_0 = _cases is _coconut_recursive_func_1  #256 (line in Coconut source)
                    except _coconut.NameError:  #256 (line in Coconut source)
                        _coconut_tre_check_0 = False  #256 (line in Coconut source)
                    if _coconut_tre_check_0:  #256 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1((Label(name), *path), t)  #256 (line in Coconut source)
                        continue  #256 (line in Coconut source)
                    else:  #256 (line in Coconut source)
                        return _coconut_tail_call_of(_cases)((Label(name), *path), t)  #256 (line in Coconut source)


            if not _coconut_match_check_5:  #257 (line in Coconut source)
                if TYPE_CHECKING:  #257 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #257 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #257 (line in Coconut source)
                    _coconut_match_set_name_ts = _coconut_sentinel  #257 (line in Coconut source)
                    path = _coconut_sentinel  #257 (line in Coconut source)
                    ts = _coconut_sentinel  #257 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #257 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #257 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #257 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, TestList):  #257 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is TestList and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, TestList, 'TestList', 1)  #257 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #257 (line in Coconut source)
                            _coconut_match_set_name_ts = _coconut_match_temp_25[0]  #257 (line in Coconut source)
                            if not _coconut_match_kwargs:  #257 (line in Coconut source)
                                _coconut_match_check_5 = True  #257 (line in Coconut source)
                if _coconut_match_check_5:  #257 (line in Coconut source)
                    path = _coconut_match_set_name_path  #257 (line in Coconut source)
                    ts = _coconut_match_set_name_ts  #257 (line in Coconut source)

                    return [found for i, t in enumerate(ts) for found in _cases((ListItem(i), *path), t)]  #257 (line in Coconut source)



            if _coconut_match_check_5 is False:  #252 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _cases:', _coconut_match_args)  #252 (line in Coconut source)
            return None  #252 (line in Coconut source)

    _coconut_recursive_func_1 = _cases  #252 (line in Coconut source)



def showPath(path: Path) -> str:  #260 (line in Coconut source)
    """
    showPath :: Path -> String
    -- its steps, starting with the outermost, separated by colons
    """  #264 (line in Coconut source)
    return ":".join(map(_show_node, reversed(path)))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showPath)  #260 (line in Coconut source)


if TYPE_CHECKING:  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    def _show_node(node: Node) -> str:  #268 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #268 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(node: Node) -> None:  #268 (line in Coconut source)
        if _coconut.isinstance(node, ListItem) or _coconut.isinstance(node, Label):  #268 (line in Coconut source)
            pass  #268 (line in Coconut source)
        else:  #268 (line in Coconut source)
            _coconut.match_must_be_total(node)  #268 (line in Coconut source)

else:  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": 'Node', "return": 'str'})  #269 (line in Coconut source)
    def _show_node(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #268 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #268 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #268 (line in Coconut source)

        if TYPE_CHECKING:  #268 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #268 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #268 (line in Coconut source)
        if not _coconut_match_check_6:  #270 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #270 (line in Coconut source)
                i = _coconut_sentinel  #270 (line in Coconut source)
            if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, ListItem):  #270 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is ListItem and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, ListItem, 'ListItem', 1)  #270 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #270 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_27[0]  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_6 = True  #270 (line in Coconut source)
            if _coconut_match_check_6:  #270 (line in Coconut source)
                i = _coconut_match_set_name_i  #270 (line in Coconut source)

                return str(i)  #270 (line in Coconut source)

        if not _coconut_match_check_6:  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #271 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #271 (line in Coconut source)
                name = _coconut_sentinel  #271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Label):  #271 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Label and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, Label, 'Label', 1)  #271 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #271 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_29[0]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_6 = True  #271 (line in Coconut source)
            if _coconut_match_check_6:  #271 (line in Coconut source)
                name = _coconut_match_set_name_name  #271 (line in Coconut source)

                if ":" in name or show(name) != '"{_coconut_format_0}"'.format(_coconut_format_0=(name)):  #271 (line in Coconut source)
                    return _coconut_tail_call_of(show)(name)  #271 (line in Coconut source)
                return name  #271 (line in Coconut source)


# Running tests:



        if _coconut_match_check_6 is False:  #268 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_node:', _coconut_match_args)  #268 (line in Coconut source)




class Counts(_coconut.typing.NamedTuple("Counts", [("cases", 'int'), ("tried", 'int'), ("errors", 'int'), ("failures", 'int')])):  #277 (line in Coconut source)
    """
    data Counts = Counts {cases, tried, errors, failures :: Int}
    """  #280 (line in Coconut source)


    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ('cases', 'tried', 'errors', 'failures')  #277 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        cases: int  #277 (line in Coconut source)
        tried: int  #277 (line in Coconut source)
        errors: int  #277 (line in Coconut source)
        failures: int  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cases, tried, errors, failures,) = _coconut.data_field_getters(4)  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cases', 'tried', 'errors', 'failures'))  #277 (line in Coconut source)

class State(_coconut.typing.NamedTuple("State", [("path", 'Path'), ("counts", 'Counts')])):  #283 (line in Coconut source)
    """
    data State = State {path :: Path, counts :: Counts}
    """  #286 (line in Coconut source)


    __slots__ = ()  #283 (line in Coconut source)
    _coconut_is_data = True  #283 (line in Coconut source)
    __match_args__ = ('path', 'counts')  #283 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #283 (line in Coconut source)
    def __eq__(self, other):  #283 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #283 (line in Coconut source)
    def __hash__(self):  #283 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #283 (line in Coconut source)
    if not TYPE_CHECKING:  #283 (line in Coconut source)
        path: Path  #283 (line in Coconut source)
        counts: Counts  #283 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #283 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #283 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #283 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #283 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #283 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, counts,) = _coconut.data_field_getters(2)  #283 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #283 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'counts'))  #283 (line in Coconut source)

def showCounts(done: Counts) -> str:  #289 (line in Coconut source)
    """
    showCounts :: Counts -> String
    """  #292 (line in Coconut source)
    return "Cases: {_coconut_format_0}  Tried: {_coconut_format_1}  Errors: {_coconut_format_2}  Failures: {_coconut_format_3}".format(_coconut_format_0=(done.cases), _coconut_format_1=(done.tried), _coconut_format_2=(done.errors), _coconut_format_3=(done.failures))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCounts)  #289 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #296 (line in Coconut source)
    """
    data Result = Success | Failure (Maybe SrcLoc) String | Error (Maybe SrcLoc) String
    """  #299 (line in Coconut source)
    __slots__ = ()  #296 (line in Coconut source)
    if TYPE_CHECKING:  #296 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[Failure], _coconut.typing.Type[Error]], ...]]'  #296 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #296 (line in Coconut source)
    else:  #296 (line in Coconut source)
        _coconut_union_variants = ('Success', 'Failure', 'Error')  #296 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #296 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.collections.namedtuple("Success", ()), _coconut.union_variant):  #300 (line in Coconut source)
    __slots__ = ()  #300 (line in Coconut source)
    _coconut_is_data = True  #300 (line in Coconut source)
    __match_args__ = ()  #300 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #300 (line in Coconut source)
    def __eq__(self, other):  #300 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #300 (line in Coconut source)
    def __hash__(self):  #300 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #300 (line in Coconut source)
    if not TYPE_CHECKING:  #300 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #300 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #300 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #300 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #300 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #300 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #300 (line in Coconut source)

class Failure(_coconut_union_Result, _coconut.typing.NamedTuple("Failure", [("msg", 'str')]), _coconut.union_variant):  #301 (line in Coconut source)
    __slots__ = ()  #301 (line in Coconut source)
    _coconut_is_data = True  #301 (line in Coconut source)
    __match_args__ = ('msg',)  #301 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #301 (line in Coconut source)
    def __eq__(self, other):  #301 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #301 (line in Coconut source)
    def __hash__(self):  #301 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #301 (line in Coconut source)
    if not TYPE_CHECKING:  #301 (line in Coconut source)
        msg: str  #301 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #301 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #301 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #301 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #301 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #301 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #301 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #301 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #301 (line in Coconut source)
class Error(_coconut_union_Result, _coconut.typing.NamedTuple("Error", [("msg", 'str')]), _coconut.union_variant):  #302 (line in Coconut source)
    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ('msg',)  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        msg: str  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #302 (line in Coconut source)


if TYPE_CHECKING:  #296 (line in Coconut source)
    Result = Success | Failure | Error  #296 (line in Coconut source)
else:  #296 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, Failure, Error)  #296 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #296 (line in Coconut source)
    Result = _coconut_union_Result  #296 (line in Coconut source)

@_coconut_tco  #305 (line in Coconut source)
def performTestCase(assertion: Assertion) -> IO[Result]:  #305 (line in Coconut source)
    """
    performTestCase :: Assertion -> IO Result
    -- (an asynchronous exception, such as KeyboardInterrupt, isn't caught)
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_(assertion), (lambda result: _judged(result.x) if (isinstance)(result, Left) else IO(Success)))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performTestCase)  #305 (line in Coconut source)


if TYPE_CHECKING:  #313 (line in Coconut source)
    @_coconut_tco  #313 (line in Coconut source)
    def _judged(exc: BaseException) -> IO[Result]:  #313 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #313 (line in Coconut source)
else:  #313 (line in Coconut source)
    @_coconut_tco  #313 (line in Coconut source)
    @_coconut_match_params('0 exc', {"exc": 'BaseException', "return": 'IO[Result]'})  #314 (line in Coconut source)
    def _judged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #313 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #313 (line in Coconut source)

        if TYPE_CHECKING:  #313 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #313 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #313 (line in Coconut source)
        if not _coconut_match_check_7:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #315 (line in Coconut source)
            if TYPE_CHECKING:  #315 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #315 (line in Coconut source)
                exc = _coconut_sentinel  #315 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #315 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, AssertionError):  #315 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_30  #315 (line in Coconut source)
                    if not _coconut_match_kwargs:  #315 (line in Coconut source)
                        _coconut_match_check_7 = True  #315 (line in Coconut source)
            if _coconut_match_check_7:  #315 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #315 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: Failure(str(exc)))  #315 (line in Coconut source)

        if not _coconut_match_check_7:  #316 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #316 (line in Coconut source)
            if TYPE_CHECKING:  #316 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #316 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #316 (line in Coconut source)
                exc = _coconut_sentinel  #316 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #316 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #316 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, (SomeAsyncException, KeyboardInterrupt, SystemExit)):  #316 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_31  #316 (line in Coconut source)
                    if not _coconut_match_kwargs:  #316 (line in Coconut source)
                        _coconut_match_check_7 = True  #316 (line in Coconut source)
            if _coconut_match_check_7:  #316 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #316 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(exc)  #316 (line in Coconut source)

        if not _coconut_match_check_7:  #317 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #317 (line in Coconut source)
            if TYPE_CHECKING:  #317 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #317 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #317 (line in Coconut source)
                exc = _coconut_sentinel  #317 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #317 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #317 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_32  #317 (line in Coconut source)
                if not _coconut_match_kwargs:  #317 (line in Coconut source)
                    _coconut_match_check_7 = True  #317 (line in Coconut source)
            if _coconut_match_check_7:  #317 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #317 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: Error("{_coconut_format_0}: {_coconut_format_1}".format(_coconut_format_0=(type(exc).__name__), _coconut_format_1=(exc))))  #317 (line in Coconut source)



        if _coconut_match_check_7 is False:  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _judged:', _coconut_match_args)  #313 (line in Coconut source)




@_coconut_tco  #320 (line in Coconut source)
def performTest(  #320 (line in Coconut source)
    reportStart: _coconut.typing.Callable[[State, T.Any], IO[T.Any]],  #321 (line in Coconut source)
    reportError: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]],  #322 (line in Coconut source)
    reportFailure: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]],  #323 (line in Coconut source)
    init: T.Any,  #324 (line in Coconut source)
    t: Test,  #325 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #326 (line in Coconut source)
    """
    performTest :: ReportStart us -> ReportProblem us -> ReportProblem us -> us -> Test -> IO (Counts, us)
    -- runs every test case, threading a state through the reports
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(foldlM(  #331 (line in Coconut source)
        _coconut_partial(_perform, reportStart, reportError, reportFailure),  #332 (line in Coconut source)
        (Counts(testCaseCount(t), 0, 0, 0), init),  #333 (line in Coconut source)
        _cases((), t)),  #334 (line in Coconut source)
        _none)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performTest)  #320 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def _perform(  #338 (line in Coconut source)
    reportStart: _coconut.typing.Callable[[State, T.Any], IO[T.Any]],  #339 (line in Coconut source)
    reportError: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]],  #340 (line in Coconut source)
    reportFailure: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]],  #341 (line in Coconut source)
    so_far: (_coconut.typing.Tuple[Counts, T.Any]),  #342 (line in Coconut source)
    case_: (_coconut.typing.Tuple[Path, Assertion]),  #343 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #344 (line in Coconut source)
    _coconut_where_done_0, _coconut_where_us_0 = so_far  #346 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_assertion_0 = case_  #347 (line in Coconut source)
    _coconut_where_tried_0 = _coconut_where_done_0._replace(tried=_coconut_where_done_0.tried + 1)  #348 (line in Coconut source)

    @_coconut_tco  #350 (line in Coconut source)
    def _coconut_where_report_0(us2: T.Any, result: Result) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #350 (line in Coconut source)
        return _coconut_tail_call_of(_reported)(result, _coconut_where_tried_0, _coconut_where_path_0, us2, reportError, reportFailure)  #351 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_report_0, None, {"T": lambda: T, "Result": lambda: Result, "IO": lambda: IO, "_coconut": lambda: _coconut, "Counts": lambda: Counts})  #350 (line in Coconut source)


    return _coconut_tail_call_of((bind))(reportStart(State(_coconut_where_path_0, _coconut_where_done_0), _coconut_where_us_0), (lambda us2: (bind)(performTestCase(_coconut_where_assertion_0), _coconut_partial(_coconut_where_report_0, us2))))  #345 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_perform)  #338 (line in Coconut source)


if TYPE_CHECKING:  #354 (line in Coconut source)
    @_coconut_tco  #354 (line in Coconut source)
    def _reported(result: Result, tried: Counts, path: Path, us: T.Any, reportError: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]], reportFailure: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]],) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #354 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #354 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(result: Result, tried: Counts, path: Path, us: T.Any, reportError: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]], reportFailure: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]],) -> None:  #354 (line in Coconut source)
        if _coconut.isinstance(result, Success) or _coconut.isinstance(result, Error) or _coconut.isinstance(result, Failure):  #354 (line in Coconut source)
            pass  #354 (line in Coconut source)
        else:  #354 (line in Coconut source)
            _coconut.match_must_be_total(result)  #354 (line in Coconut source)

else:  #354 (line in Coconut source)
    @_coconut_tco  #354 (line in Coconut source)
    @_coconut_match_params('1 result, tried, path, us, reportError, reportFailure', {"result": 'Result', "tried": 'Counts', "path": 'Path', "us": 'T.Any', "reportError": '_coconut.typing.Callable[[str, State, T.Any], IO[T.Any]]', "reportFailure": '_coconut.typing.Callable[[str, State, T.Any], IO[T.Any]]', "return": 'IO[(_coconut.typing.Tuple[Counts, T.Any])]'})  #355 (line in Coconut source)
    def _reported(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #354 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #354 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)

        if TYPE_CHECKING:  #354 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #354 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #354 (line in Coconut source)
        if not _coconut_match_check_8:  #363 (line in Coconut source)
            if TYPE_CHECKING:  #363 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_sentinel  #363 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_sentinel  #363 (line in Coconut source)
                tried = _coconut_sentinel  #363 (line in Coconut source)
                us = _coconut_sentinel  #363 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("tried" not in _coconut_match_kwargs) and ("us" not in _coconut_match_kwargs):  #363 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #363 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_match_args[1]  #363 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_match_args[3]  #363 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Success):  #363 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Success and _coconut.len(_coconut_match_temp_33) == 0 else _coconut_match_data_fields(_coconut_match_temp_33, Success, 'Success', 0)  #363 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #363 (line in Coconut source)
                        if not _coconut_match_kwargs:  #363 (line in Coconut source)
                            _coconut_match_check_8 = True  #363 (line in Coconut source)
            if _coconut_match_check_8:  #363 (line in Coconut source)
                tried = _coconut_match_set_name_tried  #363 (line in Coconut source)
                us = _coconut_match_set_name_us  #363 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: (tried, us))  #363 (line in Coconut source)

        if not _coconut_match_check_8:  #364 (line in Coconut source)
            if TYPE_CHECKING:  #364 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #364 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #364 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_sentinel  #364 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #364 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_sentinel  #364 (line in Coconut source)
                _coconut_match_set_name_reportError = _coconut_sentinel  #364 (line in Coconut source)
                msg = _coconut_sentinel  #364 (line in Coconut source)
                tried = _coconut_sentinel  #364 (line in Coconut source)
                path = _coconut_sentinel  #364 (line in Coconut source)
                us = _coconut_sentinel  #364 (line in Coconut source)
                reportError = _coconut_sentinel  #364 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("tried" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs) and ("us" not in _coconut_match_kwargs) and ("reportError" not in _coconut_match_kwargs):  #364 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #364 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_match_args[1]  #364 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[2]  #364 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_match_args[3]  #364 (line in Coconut source)
                _coconut_match_set_name_reportError = _coconut_match_args[4]  #364 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Error):  #364 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is Error and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, Error, 'Error', 1)  #364 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #364 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_36[0]  #364 (line in Coconut source)
                        if not _coconut_match_kwargs:  #364 (line in Coconut source)
                            _coconut_match_check_8 = True  #364 (line in Coconut source)
            if _coconut_match_check_8:  #364 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #364 (line in Coconut source)
                tried = _coconut_match_set_name_tried  #364 (line in Coconut source)
                path = _coconut_match_set_name_path  #364 (line in Coconut source)
                us = _coconut_match_set_name_us  #364 (line in Coconut source)
                reportError = _coconut_match_set_name_reportError  #364 (line in Coconut source)

                _coconut_where_new_0 = tried._replace(errors=tried.errors + 1)  #365 (line in Coconut source)
                return _coconut_tail_call_of((bind))(reportError(msg, State(path, _coconut_where_new_0), us), (lambda x: IO(lambda: (_coconut_where_new_0, x))))  #364 (line in Coconut source)


        if not _coconut_match_check_8:  #366 (line in Coconut source)
            if TYPE_CHECKING:  #366 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #366 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #366 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_sentinel  #366 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #366 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_sentinel  #366 (line in Coconut source)
                _coconut_match_set_name_reportFailure = _coconut_sentinel  #366 (line in Coconut source)
                msg = _coconut_sentinel  #366 (line in Coconut source)
                tried = _coconut_sentinel  #366 (line in Coconut source)
                path = _coconut_sentinel  #366 (line in Coconut source)
                us = _coconut_sentinel  #366 (line in Coconut source)
                reportFailure = _coconut_sentinel  #366 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("tried" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs) and ("us" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("reportFailure" in _coconut_match_kwargs)):  #366 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #366 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_match_args[1]  #366 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[2]  #366 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_match_args[3]  #366 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("reportFailure")  #366 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Failure):  #366 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Failure and _coconut.len(_coconut_match_temp_37) == 1 else _coconut_match_data_fields(_coconut_match_temp_37, Failure, 'Failure', 1)  #366 (line in Coconut source)
                    _coconut_match_set_name_reportFailure = _coconut_match_temp_38  #366 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #366 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_39[0]  #366 (line in Coconut source)
                        if not _coconut_match_kwargs:  #366 (line in Coconut source)
                            _coconut_match_check_8 = True  #366 (line in Coconut source)
            if _coconut_match_check_8:  #366 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #366 (line in Coconut source)
                tried = _coconut_match_set_name_tried  #366 (line in Coconut source)
                path = _coconut_match_set_name_path  #366 (line in Coconut source)
                us = _coconut_match_set_name_us  #366 (line in Coconut source)
                reportFailure = _coconut_match_set_name_reportFailure  #366 (line in Coconut source)

                _coconut_where_new_1 = tried._replace(failures=tried.failures + 1)  #367 (line in Coconut source)


                return _coconut_tail_call_of((bind))(reportFailure(msg, State(path, _coconut_where_new_1), us), (lambda x: IO(lambda: (_coconut_where_new_1, x))))  #366 (line in Coconut source)


        if _coconut_match_check_8 is False:  #354 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reported:', _coconut_match_args)  #354 (line in Coconut source)




class PutText(_coconut.typing.NamedTuple("PutText", [("put", '_coconut.typing.Callable[[str, bool, T.Any], IO[T.Any]]'), ("init", 'T.Any')])):  #370 (line in Coconut source)
    """
    data PutText st = PutText (String -> Bool -> st -> IO st) st
    -- what to do with each line of a report, given whether it's a lasting one
    --  (rather than progress), and a state
    """  #375 (line in Coconut source)


    __slots__ = ()  #370 (line in Coconut source)
    _coconut_is_data = True  #370 (line in Coconut source)
    __match_args__ = ('put', 'init')  #370 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #370 (line in Coconut source)
    def __eq__(self, other):  #370 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #370 (line in Coconut source)
    def __hash__(self):  #370 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #370 (line in Coconut source)
    if not TYPE_CHECKING:  #370 (line in Coconut source)
        put: _coconut.typing.Callable[[str, bool, T.Any], IO[T.Any]]  #370 (line in Coconut source)
        init: T.Any  #370 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #370 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #370 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #370 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #370 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #370 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (put, init,) = _coconut.data_field_getters(2)  #370 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #370 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('put', 'init'))  #370 (line in Coconut source)

def putTextToHandle(handle: T.Any, progress: bool) -> PutText:  #378 (line in Coconut source)
    """
    putTextToHandle :: Handle -> Bool -> PutText Int
    -- writes to handle, with the progress, on one line, only if progress
    """  #382 (line in Coconut source)
    return PutText(_coconut_partial(_put_line, handle, progress), 0)  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putTextToHandle)  #378 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def _put_line(handle: T.Any, progress: bool, line: str, lasting: bool, width: int) -> IO[int]:  #386 (line in Coconut source)
# (width is that of the progress that's on the line now)
    return _coconut_tail_call_of(IO)(lambda: (  #388 (line in Coconut source)
        (handle.write("\r" + line.ljust(width) + "\n" if width else line + "\n"), 0)[1] if lasting  #389 (line in Coconut source)
        else (handle.write("\r" + line.ljust(width)), handle.flush(), len(line))[2] if progress  #390 (line in Coconut source)
        else width))  #391 (line in Coconut source)


#: putTextToShowS :: PutText ShowS
#: -- gathers the lasting lines
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_line)  #386 (line in Coconut source)


putTextToShowS: PutText = PutText(  #397 (line in Coconut source)
    lambda line, lasting, func: IO(lambda: (lambda s: func(line + "\n" + s)) if lasting else func), ident)  #398 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #397 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def runTestText(out: PutText, t: Test) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #402 (line in Coconut source)
    """
    runTestText :: PutText st -> Test -> IO (Counts, st)
    """  #405 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #406 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #406 (line in Coconut source)
        _coconut_match_check_9 = False  #406 (line in Coconut source)
        if TYPE_CHECKING:  #406 (line in Coconut source)
            _coconut_match_set_name_done = _coconut_sentinel  #406 (line in Coconut source)
            _coconut_match_set_name_us = _coconut_sentinel  #406 (line in Coconut source)
            done = _coconut_sentinel  #406 (line in Coconut source)
            us = _coconut_sentinel  #406 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #412 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #406 (line in Coconut source)
        if _coconut_match_args_len == 1:  #406 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_args[0]  #406 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2):  #406 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_40[0]  #406 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_match_temp_40[1]  #406 (line in Coconut source)
                if not _coconut_match_kwargs:  #406 (line in Coconut source)
                    _coconut_match_check_9 = True  #406 (line in Coconut source)
        if _coconut_match_check_9:  #406 (line in Coconut source)
            done = _coconut_match_set_name_done  #406 (line in Coconut source)
            us = _coconut_match_set_name_us  #406 (line in Coconut source)
        if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #406 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \') `bind` (def ((done, us)) => out.put(showCounts(done), True, us) `bind` (us2 => IO(() => (done, us2))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #406 (line in Coconut source)
        if _coconut_match_check_9 is False:  #406 (line in Coconut source)
            raise _coconut_FunctionMatchError(') `bind` (def ((done, us)) => out.put(showCounts(done), True, us) `bind` (us2 => IO(() => (done, us2))))', _coconut_match_args)  #406 (line in Coconut source)
        return _coconut_tail_call_of((bind))(out.put(showCounts(done), True, us), (lambda us2: IO(lambda: (done, us2))))  #412 (line in Coconut source)

    return _coconut_tail_call_of((bind))(performTest(  #406 (line in Coconut source)
        lambda state, us: out.put(showCounts(state.counts), False, us),  #407 (line in Coconut source)
        _coconut_partial(_report_problem, out, "Error:", "Error in:   "),  #408 (line in Coconut source)
        _coconut_partial(_report_problem, out, "Failure:", "Failure in: "),  #409 (line in Coconut source)
        out.init,  #410 (line in Coconut source)
        t), (_coconut_lambda_0))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTestText)  #402 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def _report_problem(out: PutText, bare: str, titled: str, msg: str, state: State, us: T.Any) -> IO[T.Any]:  #415 (line in Coconut source)
    return _coconut_tail_call_of(out.put)("### {_coconut_format_0}\n{_coconut_format_1}".format(_coconut_format_0=(titled + showPath(state.path) if state.path else bare), _coconut_format_1=(msg)), True, us)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report_problem)  #415 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def runTestTT(t: Test) -> IO[Counts]:  #419 (line in Coconut source)
    """
    runTestTT :: Test -> IO Counts
    -- runs t, reporting on stderr
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(IO(lambda: putTextToHandle(_sys.stderr, _sys.stderr.isatty())), (lambda out: runTestText(out, t))),  #424 (line in Coconut source)
        (lambda result: IO(lambda: result[0])))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTestTT)  #419 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def runTestTTAndExit(t: Test) -> IO[T.Any]:  #429 (line in Coconut source)
    """
    runTestTTAndExit :: Test -> IO ()
    -- runTestTT, and then exits, successfully if every test passed
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runTestTT(t), (lambda done: exitSuccess if done.errors + done.failures == 0 else exitFailure))  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTestTTAndExit)  #429 (line in Coconut source)


__all__ = [  #437 (line in Coconut source)
    "Test",  #438 (line in Coconut source)
    "label",  #439 (line in Coconut source)
    "FailureReason",  #440 (line in Coconut source)
    "Reason",  #441 (line in Coconut source)
    "ExpectedButGot",  #442 (line in Coconut source)
    "formatFailureReason",  #443 (line in Coconut source)
    "HUnitFailure",  #444 (line in Coconut source)
    "assertFailure",  #445 (line in Coconut source)
    "assertBool",  #446 (line in Coconut source)
    "assertString",  #447 (line in Coconut source)
    "assertEqual",  #448 (line in Coconut source)
    "assertionPredicate",  #449 (line in Coconut source)
    "assert_",  #450 (line in Coconut source)
    "test",  #451 (line in Coconut source)
    "testCaseCount",  #452 (line in Coconut source)
    "Node",  #453 (line in Coconut source)
    "testCasePaths",  #454 (line in Coconut source)
    "showPath",  #455 (line in Coconut source)
    "Counts",  #456 (line in Coconut source)
    "State",  #457 (line in Coconut source)
    "showCounts",  #458 (line in Coconut source)
    "Result",  #459 (line in Coconut source)
    "performTestCase",  #460 (line in Coconut source)
    "performTest",  #461 (line in Coconut source)
    "PutText",  #462 (line in Coconut source)
    "putTextToHandle",  #463 (line in Coconut source)
    "putTextToShowS",  #464 (line in Coconut source)
    "runTestText",  #465 (line in Coconut source)
    "runTestTT",  #466 (line in Coconut source)
    "runTestTTAndExit", "_coconut_op_U40_U3d_U3f", "_coconut_op_U40_U3f_U3d", "_coconut_op_U40_U3f", "_coconut_op_U7e_U3d_U3f", "_coconut_op_U7e_U3f_U3d", "_coconut_op_U7e_U3f"]  #467 (line in Coconut source)
