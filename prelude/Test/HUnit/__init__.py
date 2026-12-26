#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x96677a12

# Compiled with Coconut version 3.4.0-post_dev75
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



import sys as _sys  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_FailureReason = _coconut.class_named(_coconut_py_str('FailureReason'))(_coconut_union_FailureReason)  #31 (line in Coconut source)
class Reason(_coconut_union_FailureReason, _coconut.NamedTuple("Reason", [("message", 'str')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('message',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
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
class ExpectedButGot(_coconut_union_FailureReason, _coconut.NamedTuple("ExpectedButGot", [("preface", 'Maybe[str]'), ("expected", 'str'), ("actual", 'str')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('preface', 'expected', 'actual')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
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

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #39 (line in Coconut source)
            if _coconut.isinstance(reason, Reason) or _coconut.isinstance(reason, ExpectedButGot):  #39 (line in Coconut source)
                pass  #39 (line in Coconut source)
            else:  #39 (line in Coconut source)
                _coconut.match_must_be_total(reason)  #39 (line in Coconut source)
        if _coconut.isinstance(reason, Reason):  #44 (line in Coconut source)
            msg = reason.message  #44 (line in Coconut source)
            return msg  #44 (line in Coconut source)
        if _coconut.isinstance(reason, ExpectedButGot):  #45 (line in Coconut source)
            preface = reason.preface  #45 (line in Coconut source)
            expected = reason.expected  #45 (line in Coconut source)
            actual = reason.actual  #45 (line in Coconut source)
            return "\n".join(  #46 (line in Coconut source)
                [x for x in preface if x] + [f"expected: {expected}", f" but got: {actual}"])  #47 (line in Coconut source)


        raise _coconut.NotImplementedError  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    @_coconut_match_params('1 reason', {"reason": 'FailureReason', "return": 'str'})  #39 (line in Coconut source)
    def formatFailureReason(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)
        """
    formatFailureReason :: FailureReason -> String
    """  #39 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #39 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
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

                return "\n".join(  #46 (line in Coconut source)
                    [x for x in preface if x] + [f"expected: {expected}", f" but got: {actual}"])  #47 (line in Coconut source)



        if _coconut_match_check_0 is False:  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formatFailureReason', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




class HUnitFailure(AssertionError):  #51 (line in Coconut source)
    """
    data HUnitFailure = HUnitFailure (Maybe SrcLoc) FailureReason
    -- location is where the assertion was made, for those that say (as
    --  Test.Hspec's do)
    """  #56 (line in Coconut source)

    def __init__(self, reason: FailureReason, location: Maybe[SrcLoc]=nothing) -> None:  #58 (line in Coconut source)
        super().__init__(formatFailureReason(reason))  #59 (line in Coconut source)
        self.reason = reason  # NOQA (setting an attribute of a new exception)  #60 (line in Coconut source)
        self.location = location  # NOQA (setting an attribute of a new exception)  #61 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (setting an attribute of a new exception)  #61 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (setting an attribute of a new exception)  #61 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    Assertion = _coconut.TypeAliasType("Assertion", 'IO[Unit]')  # type: _coconut.typing.TypeAlias  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    Assertion = _coconut_type_alias('Assertion', 'IO[Unit]', _coconut.globals())  #64 (line in Coconut source)



# Assertions:


@_coconut_tco  #70 (line in Coconut source)
def assertFailure(msg: str) -> IO[T.Any]:  #70 (line in Coconut source)
    """
    assertFailure :: String -> IO a
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _fail(msg))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertFailure)  #70 (line in Coconut source)


def _fail(msg: str) -> T.NoReturn:  #77 (line in Coconut source)
    raise HUnitFailure(Reason(msg))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #77 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def assertBool(msg: str, cond: bool) -> Assertion:  #81 (line in Coconut source)
    """
    assertBool :: String -> Bool -> Assertion
    -- fails with msg if cond is False
    """  #85 (line in Coconut source)
    if cond:  #86 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #86 (line in Coconut source)
    return _coconut_tail_call_of(assertFailure)(msg)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertBool)  #81 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def assertString(msg: str) -> Assertion:  #89 (line in Coconut source)
    """
    assertString :: String -> Assertion
    -- fails with msg if it isn't empty
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(assertBool)(msg, msg == "")  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertString)  #89 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def assertEqual(preface: str, expected: T.Any, actual: T.Any) -> Assertion:  #97 (line in Coconut source)
    """
    assertEqual :: (Eq a, Show a) => String -> a -> a -> Assertion
    """  #100 (line in Coconut source)
    if actual == expected:  #101 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #101 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #102 (line in Coconut source)
            lambda: _raise(  #103 (line in Coconut source)
                HUnitFailure(  #104 (line in Coconut source)
                    ExpectedButGot(Just(preface), _shown(expected), _shown(actual)))))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertEqual)  #97 (line in Coconut source)


def _raise(exc: BaseException) -> T.NoReturn:  #112 (line in Coconut source)
    raise exc  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #112 (line in Coconut source)


def _shown(x: T.Any) -> str:  #116 (line in Coconut source)
    _coconut_where_shown_0 = safe_call(show, x)  #118 (line in Coconut source)


    return T.cast(str, repr(x) if _coconut_where_shown_0.error else _coconut_where_shown_0.result)  #117 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #116 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def assertionPredicate(cond: T.Any) -> IO[bool]:  #121 (line in Coconut source)
        """
    assertionPredicate :: AssertionPredicable t => t -> IO Bool
    """  #121 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #126 (line in Coconut source)
        if _coconut.is_instance(cond, _coconut_case_instance_0):  #126 (line in Coconut source)
            _coconut_case_cond_0 = cond  #126 (line in Coconut source)
            return (bind)(_coconut_case_cond_0, assertionPredicate)  #126 (line in Coconut source)
        return (asTypeOf)(pure(bool(cond)), _none)  #127 (line in Coconut source)


else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('0 cond', {"cond": 'T.Any', "return": 'IO[bool]'})  #121 (line in Coconut source)
    def assertionPredicate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        """
    assertionPredicate :: AssertionPredicable t => t -> IO Bool
    """  #121 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #121 (line in Coconut source)
        if not _coconut_match_check_1:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cond" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cond")  #126 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, IO):  #126 (line in Coconut source)
                    _coconut_match_set_name_cond = _coconut_match_temp_4  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_1 = True  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #126 (line in Coconut source)

                return _coconut_tail_call_of((bind))(cond, assertionPredicate)  #126 (line in Coconut source)

        if not _coconut_match_check_1:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cond" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cond")  #127 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_match_temp_5  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_1 = True  #127 (line in Coconut source)
            if _coconut_match_check_1:  #127 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #127 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(pure(bool(cond)), _none)  #127 (line in Coconut source)



        if _coconut_match_check_1 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def assertionPredicate', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




_none: IO[T.Any] = IO(lambda: None)  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)


if TYPE_CHECKING:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def assert_(t: T.Any) -> Assertion:  #133 (line in Coconut source)
        """
    assert :: Assertable t => t -> Assertion
    -- t can be (), a bool, a message (which passes if it's empty), a list of
    --  those, or an action that gives one of them
    """  #133 (line in Coconut source)

        if _coconut.isinstance(t, str):  #140 (line in Coconut source)
            _coconut_case_t_0 = t  #140 (line in Coconut source)
            return (asTypeOf)(assertString(_coconut_case_t_0), _none)  #140 (line in Coconut source)
        if _coconut.isinstance(t, _coconut.abc.Sequence) and not _coconut.isinstance(t, (_coconut.str, _coconut.bytes)) and _coconut.len(t) == 0:  #141 (line in Coconut source)
            return (asTypeOf)(pure(()), _none)  #141 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #142 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_1):  #142 (line in Coconut source)
            _coconut_case_t_1 = t  #142 (line in Coconut source)
            return (bind)(_coconut_case_t_1, assert_)  #142 (line in Coconut source)
        if _coconut.isinstance(t, list):  #143 (line in Coconut source)
            _coconut_case_t_2 = _coconut_sentinel  #143 (line in Coconut source)
            return (asTypeOf)(mapM_(assert_, _coconut_case_t_2), _none)  #143 (line in Coconut source)
        _coconut_case_t_3 = _coconut_sentinel  #144 (line in Coconut source)
        return (asTypeOf)(assertBool("", bool(_coconut_case_t_3)), _none)  #144 (line in Coconut source)


# Tests:


else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'Assertion'})  #133 (line in Coconut source)
    def assert_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        """
    assert :: Assertable t => t -> Assertion
    -- t can be (), a bool, a message (which passes if it's empty), a list of
    --  those, or an action that gives one of them
    """  #133 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #133 (line in Coconut source)
        if not _coconut_match_check_2:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #140 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, str):  #140 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_6  #140 (line in Coconut source)
                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                        _coconut_match_check_2 = True  #140 (line in Coconut source)
            if _coconut_match_check_2:  #140 (line in Coconut source)
                t = _coconut_match_set_name_t  #140 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(assertString(t), _none)  #140 (line in Coconut source)

        if not _coconut_match_check_2:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #141 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 0):  #141 (line in Coconut source)
                    if not _coconut_match_kwargs:  #141 (line in Coconut source)
                        _coconut_match_check_2 = True  #141 (line in Coconut source)
            if _coconut_match_check_2:  #141 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #141 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(pure(()), _none)  #141 (line in Coconut source)

        if not _coconut_match_check_2:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #142 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, IO):  #142 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_8  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_2 = True  #142 (line in Coconut source)
            if _coconut_match_check_2:  #142 (line in Coconut source)
                t = _coconut_match_set_name_t  #142 (line in Coconut source)

                return _coconut_tail_call_of((bind))(t, assert_)  #142 (line in Coconut source)

        if not _coconut_match_check_2:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #143 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, list):  #143 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_9  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_2 = True  #143 (line in Coconut source)
            if _coconut_match_check_2:  #143 (line in Coconut source)
                t = _coconut_match_set_name_t  #143 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(mapM_(assert_, t), _none)  #143 (line in Coconut source)

        if not _coconut_match_check_2:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #144 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_10  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_2 = True  #144 (line in Coconut source)
            if _coconut_match_check_2:  #144 (line in Coconut source)
                t = _coconut_match_set_name_t  #144 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(assertBool("", bool(t)), _none)  #144 (line in Coconut source)






        if _coconut_match_check_2 is False:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def assert_', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)




class _coconut_union_Test(_coconut.union_base):  #150 (line in Coconut source)
    """
    data Test = TestCase Assertion | TestList [Test] | TestLabel String Test
    """  #153 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    if TYPE_CHECKING:  #150 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TestCase], _coconut.typing.Type[TestList], _coconut.typing.Type[TestLabel]], ...]]'  #150 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Test]]'  #150 (line in Coconut source)
    else:  #150 (line in Coconut source)
        _coconut_union_variants = ('TestCase', 'TestList', 'TestLabel')  #150 (line in Coconut source)
    # (so that pytest doesn't try to collect these)
    __test__ = False  #159 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #150 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Test = _coconut.class_named(_coconut_py_str('Test'))(_coconut_union_Test)  #150 (line in Coconut source)
class TestCase(_coconut_union_Test, _coconut.NamedTuple("TestCase", [("assertion", 'Assertion')]), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('assertion',)  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        assertion: Assertion  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (assertion,) = _coconut.data_field_getters(1)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('assertion',))  #154 (line in Coconut source)
class TestList(_coconut_union_Test, _coconut.NamedTuple("TestList", [("tests", 'T.List[Test]')]), _coconut.union_variant):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ('tests',)  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        tests: T.List[Test]  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests,) = _coconut.data_field_getters(1)  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests',))  #155 (line in Coconut source)
class TestLabel(_coconut_union_Test, _coconut.NamedTuple("TestLabel", [("name", 'str'), ("test", 'Test')]), _coconut.union_variant):  #156 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('name', 'test')  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        name: str  #156 (line in Coconut source)
        test: Test  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, test,) = _coconut.data_field_getters(2)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'test'))  #156 (line in Coconut source)
if TYPE_CHECKING:  #150 (line in Coconut source)
    Test = TestCase | TestList | TestLabel  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    _coconut_union_Test.__union_variants__ = (TestCase, TestList, TestLabel)  #150 (line in Coconut source)
    _coconut_union_Test.__union__ = _coconut_union_Test  #150 (line in Coconut source)
    Test = _coconut_union_Test  #150 (line in Coconut source)

if TYPE_CHECKING:  #162 (line in Coconut source)
    def test(t: T.Any) -> Test:  #162 (line in Coconut source)
        """
    test :: Testable t => t -> Test
    -- a Test from a Test, an assertion, or a list of them
    """  #162 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(Test, _coconut.typing.cast(Test, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #168 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_2):  #168 (line in Coconut source)
            _coconut_case_t_4 = t  #168 (line in Coconut source)
            return _coconut_case_t_4  #168 (line in Coconut source)
        _coconut_case_item_0 = t  #169 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_abc.Iterable, _coconut.typing.cast(_abc.Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #169 (line in Coconut source)
        if _coconut.bool():  #170 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_3)  #170 (line in Coconut source)
            _coconut_case_t_5 = _coconut_case_item_0  #170 (line in Coconut source)
            if not (isinstance)(_coconut_case_t_5, (str, tuple)):  #170 (line in Coconut source)
                return TestList(list(map(test, _coconut_case_t_5)))  #171 (line in Coconut source)
        _coconut_case_t_6 = _coconut_sentinel  #172 (line in Coconut source)
        return TestCase(assert_(_coconut_case_t_6))  #172 (line in Coconut source)


else:  #162 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'Test'})  #162 (line in Coconut source)
    def test(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)
        """
    test :: Testable t => t -> Test
    -- a Test from a Test, an assertion, or a list of them
    """  #162 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #162 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #162 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #162 (line in Coconut source)
        if not _coconut_match_check_3:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #168 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, Test):  #168 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_11  #168 (line in Coconut source)
                    if not _coconut_match_kwargs:  #168 (line in Coconut source)
                        _coconut_match_check_3 = True  #168 (line in Coconut source)
            if _coconut_match_check_3:  #168 (line in Coconut source)
                t = _coconut_match_set_name_t  #168 (line in Coconut source)

                return t  #168 (line in Coconut source)

        if not _coconut_match_check_3:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #169 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, _abc.Iterable):  #169 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_12  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_3 = True  #169 (line in Coconut source)
            if _coconut_match_check_3:  #169 (line in Coconut source)
                t = _coconut_match_set_name_t  #169 (line in Coconut source)
                if not (isinstance)(t, (str, tuple)):  #170 (line in Coconut source)

                    return TestList(list(map(test, t)))  #171 (line in Coconut source)
                else:  #170 (line in Coconut source)
                    _coconut_match_check_3 = False  #169 (line in Coconut source)

        if not _coconut_match_check_3:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #172 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_13  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_3 = True  #172 (line in Coconut source)
            if _coconut_match_check_3:  #172 (line in Coconut source)
                t = _coconut_match_set_name_t  #172 (line in Coconut source)

                return TestCase(assert_(t))  #172 (line in Coconut source)



        if _coconut_match_check_3 is False:  #162 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def test', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)




def label(name: str, t: T.Any) -> Test:  #175 (line in Coconut source)
    """
    (~:) :: Testable t => String -> t -> Test
    """  #178 (line in Coconut source)
    return TestLabel(name, test(t))  #179 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #175 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _coconut_op_U40_U3d_U3f(expected: T.Any, actual: T.Any) -> Assertion:  #190 (line in Coconut source)
    """
    (@=?) :: (Eq a, Show a) => a -> a -> Assertion
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(assertEqual)("", expected, actual)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3d_U3f)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def _coconut_op_U40_U3f_U3d(actual: T.Any, expected: T.Any) -> Assertion:  #197 (line in Coconut source)
    """
    (@?=) :: (Eq a, Show a) => a -> a -> Assertion
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(assertEqual)("", expected, actual)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3f_U3d)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def _coconut_op_U40_U3f(cond: T.Any, msg: str) -> Assertion:  #204 (line in Coconut source)
    """
    (@?) :: AssertionPredicable t => t -> String -> Assertion
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of((bind))(assertionPredicate(cond), _coconut_partial(assertBool, msg))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3f)  #204 (line in Coconut source)


def _coconut_op_U7e_U3d_U3f(expected: T.Any, actual: T.Any) -> Test:  #211 (line in Coconut source)
    """
    (~=?) :: (Eq a, Show a) => a -> a -> Test
    """  #214 (line in Coconut source)
    return TestCase(assertEqual("", expected, actual))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3d_U3f)  #211 (line in Coconut source)


def _coconut_op_U7e_U3f_U3d(actual: T.Any, expected: T.Any) -> Test:  #218 (line in Coconut source)
    """
    (~?=) :: (Eq a, Show a) => a -> a -> Test
    """  #221 (line in Coconut source)
    return TestCase(assertEqual("", expected, actual))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3f_U3d)  #218 (line in Coconut source)


def _coconut_op_U7e_U3f(cond: T.Any, msg: str) -> Test:  #225 (line in Coconut source)
    """
    (~?) :: AssertionPredicable t => t -> String -> Test
    """  #228 (line in Coconut source)
    return TestCase((_coconut_op_U40_U3f)(cond, msg))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3f)  #225 (line in Coconut source)


if TYPE_CHECKING:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    def testCaseCount(t: Test) -> int:  #232 (line in Coconut source)
        """
    testCaseCount :: Test -> Int
    """  #232 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #232 (line in Coconut source)
            if _coconut.isinstance(t, TestCase) or _coconut.isinstance(t, TestList) or _coconut.isinstance(t, TestLabel):  #232 (line in Coconut source)
                pass  #232 (line in Coconut source)
            else:  #232 (line in Coconut source)
                _coconut.match_must_be_total(t)  #232 (line in Coconut source)
        if _coconut.isinstance(t, TestCase):  #237 (line in Coconut source)
            return 1  #237 (line in Coconut source)
        if _coconut.isinstance(t, TestList):  #238 (line in Coconut source)
            ts = t.tests  #238 (line in Coconut source)
            return sum(map(testCaseCount, ts))  #238 (line in Coconut source)
        if _coconut.isinstance(t, TestLabel):  #239 (line in Coconut source)
            _coconut_case_t_7 = t.test  #239 (line in Coconut source)
            return testCaseCount(_coconut_case_t_7)  #239 (line in Coconut source)


        raise _coconut.NotImplementedError  #232 (line in Coconut source)
else:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'Test', "return": 'int'})  #232 (line in Coconut source)
    def testCaseCount(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)
        """
    testCaseCount :: Test -> Int
    """  #232 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #232 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #232 (line in Coconut source)
        while True:  #232 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #232 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
            if not _coconut_match_check_4:  #237 (line in Coconut source)
                if _coconut_match_args_len == 1:  #237 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #237 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, TestCase):  #237 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is TestCase and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, TestCase, 'TestCase', 1)  #237 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #237 (line in Coconut source)
                            if not _coconut_match_kwargs:  #237 (line in Coconut source)
                                _coconut_match_check_4 = True  #237 (line in Coconut source)
                if _coconut_match_check_4:  #237 (line in Coconut source)

                    return 1  #237 (line in Coconut source)

            if not _coconut_match_check_4:  #238 (line in Coconut source)
                if _coconut_match_args_len == 1:  #238 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #238 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, TestList):  #238 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is TestList and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, TestList, 'TestList', 1)  #238 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #238 (line in Coconut source)
                            _coconut_match_set_name_ts = _coconut_match_temp_17[0]  #238 (line in Coconut source)
                            if not _coconut_match_kwargs:  #238 (line in Coconut source)
                                _coconut_match_check_4 = True  #238 (line in Coconut source)
                if _coconut_match_check_4:  #238 (line in Coconut source)
                    ts = _coconut_match_set_name_ts  #238 (line in Coconut source)

                    return sum(map(testCaseCount, ts))  #238 (line in Coconut source)

            if not _coconut_match_check_4:  #239 (line in Coconut source)
                if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #239 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, TestLabel):  #239 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is TestLabel and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, TestLabel, 'TestLabel', 2)  #239 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #239 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_19[1]  #239 (line in Coconut source)
                            if not _coconut_match_kwargs:  #239 (line in Coconut source)
                                _coconut_match_check_4 = True  #239 (line in Coconut source)
                if _coconut_match_check_4:  #239 (line in Coconut source)
                    t = _coconut_match_set_name_t  #239 (line in Coconut source)

                    try:  #239 (line in Coconut source)
                        _coconut_tre_check_0 = testCaseCount is _coconut_recursive_func_0  #239 (line in Coconut source)
                    except _coconut.NameError:  #239 (line in Coconut source)
                        _coconut_tre_check_0 = False  #239 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #239 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(t)  #239 (line in Coconut source)
                        continue  #239 (line in Coconut source)
                    else:  #239 (line in Coconut source)
                        return _coconut_tail_call_of(testCaseCount)(t)  #239 (line in Coconut source)




            if _coconut_match_check_4 is False:  #232 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def testCaseCount', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)
            return None  #232 (line in Coconut source)

    _coconut_recursive_func_0 = testCaseCount  #232 (line in Coconut source)



class _coconut_union_Node(_coconut.union_base):  #242 (line in Coconut source)
    """
    data Node = ListItem Int | Label String
    -- a step of the way to a test case
    """  #246 (line in Coconut source)
    __slots__ = ()  #242 (line in Coconut source)
    if TYPE_CHECKING:  #242 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ListItem], _coconut.typing.Type[Label]], ...]]'  #242 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Node]]'  #242 (line in Coconut source)
    else:  #242 (line in Coconut source)
        _coconut_union_variants = ('ListItem', 'Label')  #242 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Node = _coconut.class_named(_coconut_py_str('Node'))(_coconut_union_Node)  #242 (line in Coconut source)
class ListItem(_coconut_union_Node, _coconut.NamedTuple("ListItem", [("index", 'int')]), _coconut.union_variant):  #247 (line in Coconut source)
    __slots__ = ()  #247 (line in Coconut source)
    _coconut_is_data = True  #247 (line in Coconut source)
    __match_args__ = ('index',)  #247 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #247 (line in Coconut source)
    def __eq__(self, other):  #247 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #247 (line in Coconut source)
    def __hash__(self):  #247 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        index: int  #247 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #247 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #247 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #247 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #247 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #247 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #247 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #247 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #247 (line in Coconut source)
class Label(_coconut_union_Node, _coconut.NamedTuple("Label", [("name", 'str')]), _coconut.union_variant):  #248 (line in Coconut source)
    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('name',)  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        name: str  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #248 (line in Coconut source)


# (the innermost step comes first)
if TYPE_CHECKING:  #242 (line in Coconut source)
    Node = ListItem | Label  #242 (line in Coconut source)
else:  #242 (line in Coconut source)
    _coconut_union_Node.__union_variants__ = (ListItem, Label)  #242 (line in Coconut source)
    _coconut_union_Node.__union__ = _coconut_union_Node  #242 (line in Coconut source)
    Node = _coconut_union_Node  #242 (line in Coconut source)

if TYPE_CHECKING:  #252 (line in Coconut source)
    Path = _coconut.TypeAliasType("Path", 'T.Tuple[Node, ...]')  # type: _coconut.typing.TypeAlias  #252 (line in Coconut source)
else:  #252 (line in Coconut source)
    Path = _coconut_type_alias('Path', 'T.Tuple[Node, ...]', _coconut.globals())  #252 (line in Coconut source)



def testCasePaths(t: Test) -> T.List[Path]:  #255 (line in Coconut source)
    """
    testCasePaths :: Test -> [Path]
    """  #258 (line in Coconut source)
    return [path for path, _ in _cases((), t)]  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testCasePaths)  #255 (line in Coconut source)


if TYPE_CHECKING:  #262 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    def _cases(path: Path, t: Test) -> T.List[(_coconut.typing.Tuple[Path, Assertion])]:  #262 (line in Coconut source)
        # (the test cases in a test, with their paths)
        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #262 (line in Coconut source)
            if _coconut.isinstance(t, TestCase) or _coconut.isinstance(t, TestLabel) or _coconut.isinstance(t, TestList):  #262 (line in Coconut source)
                pass  #262 (line in Coconut source)
            else:  #262 (line in Coconut source)
                _coconut.match_must_be_total(t)  #262 (line in Coconut source)
        if _coconut.isinstance(t, TestCase):  #265 (line in Coconut source)
            assertion = t.assertion  #265 (line in Coconut source)
            return [(path, assertion),]  #265 (line in Coconut source)
        if _coconut.isinstance(t, TestLabel):  #266 (line in Coconut source)
            name = t.name  #266 (line in Coconut source)
            _coconut_case_t_8 = t.test  #266 (line in Coconut source)
            return _cases((Label(name), *path), _coconut_case_t_8)  #266 (line in Coconut source)
        if _coconut.isinstance(t, TestList):  #268 (line in Coconut source)
            ts = t.tests  #268 (line in Coconut source)
            return [found for i, t in enumerate(ts) for found in _cases((ListItem(i), *path), t)]  #268 (line in Coconut source)


        raise _coconut.NotImplementedError  #262 (line in Coconut source)
else:  #262 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    @_coconut_match_params('2 path, t', {"path": 'Path', "t": 'Test', "return": 'T.List[(_coconut.typing.Tuple[Path, Assertion])]'})  #262 (line in Coconut source)
    def _cases(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #262 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #262 (line in Coconut source)
        while True:  #262 (line in Coconut source)
            _coconut_match_check_5 = False  # type: _coconut.bool  #262 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
            if not _coconut_match_check_5:  #265 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #265 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #265 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1]  #265 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, TestCase):  #265 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is TestCase and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, TestCase, 'TestCase', 1)  #265 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #265 (line in Coconut source)
                            _coconut_match_set_name_assertion = _coconut_match_temp_21[0]  #265 (line in Coconut source)
                            if not _coconut_match_kwargs:  #265 (line in Coconut source)
                                _coconut_match_check_5 = True  #265 (line in Coconut source)
                if _coconut_match_check_5:  #265 (line in Coconut source)
                    path = _coconut_match_set_name_path  #265 (line in Coconut source)
                    assertion = _coconut_match_set_name_assertion  #265 (line in Coconut source)

                    return [(path, assertion),]  #265 (line in Coconut source)

            if not _coconut_match_check_5:  #266 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #266 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #266 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #266 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, TestLabel):  #266 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is TestLabel and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, TestLabel, 'TestLabel', 2)  #266 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #266 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_23[0]  #266 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_23[1]  #266 (line in Coconut source)
                            if not _coconut_match_kwargs:  #266 (line in Coconut source)
                                _coconut_match_check_5 = True  #266 (line in Coconut source)
                if _coconut_match_check_5:  #266 (line in Coconut source)
                    path = _coconut_match_set_name_path  #266 (line in Coconut source)
                    name = _coconut_match_set_name_name  #266 (line in Coconut source)
                    t = _coconut_match_set_name_t  #266 (line in Coconut source)

                    try:  #266 (line in Coconut source)
                        _coconut_tre_check_0 = _cases is _coconut_recursive_func_1  #266 (line in Coconut source)
                    except _coconut.NameError:  #266 (line in Coconut source)
                        _coconut_tre_check_0 = False  #266 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #266 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1((Label(name), *path), t)  #266 (line in Coconut source)
                        continue  #266 (line in Coconut source)
                    else:  #266 (line in Coconut source)
                        return _coconut_tail_call_of(_cases)((Label(name), *path), t)  #266 (line in Coconut source)


            if not _coconut_match_check_5:  #267 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #267 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #267 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #267 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, TestList):  #267 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is TestList and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, TestList, 'TestList', 1)  #267 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #267 (line in Coconut source)
                            _coconut_match_set_name_ts = _coconut_match_temp_25[0]  #267 (line in Coconut source)
                            if not _coconut_match_kwargs:  #267 (line in Coconut source)
                                _coconut_match_check_5 = True  #267 (line in Coconut source)
                if _coconut_match_check_5:  #267 (line in Coconut source)
                    path = _coconut_match_set_name_path  #267 (line in Coconut source)
                    ts = _coconut_match_set_name_ts  #267 (line in Coconut source)

                    return [found for i, t in enumerate(ts) for found in _cases((ListItem(i), *path), t)]  #268 (line in Coconut source)



            if _coconut_match_check_5 is False:  #262 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _cases', _coconut_match_args, _coconut_match_kwargs)  #262 (line in Coconut source)
            return None  #262 (line in Coconut source)

    _coconut_recursive_func_1 = _cases  #262 (line in Coconut source)



def showPath(path: Path) -> str:  #272 (line in Coconut source)
    """
    showPath :: Path -> String
    -- its steps, starting with the outermost, separated by colons
    """  #276 (line in Coconut source)
    return ":".join(map(_show_node, reversed(path)))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showPath)  #272 (line in Coconut source)


if TYPE_CHECKING:  #280 (line in Coconut source)
    @_coconut_tco  #280 (line in Coconut source)
    def _show_node(node: Node) -> str:  #280 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #280 (line in Coconut source)
            if _coconut.isinstance(node, ListItem) or _coconut.isinstance(node, Label):  #280 (line in Coconut source)
                pass  #280 (line in Coconut source)
            else:  #280 (line in Coconut source)
                _coconut.match_must_be_total(node)  #280 (line in Coconut source)
        if _coconut.isinstance(node, ListItem):  #282 (line in Coconut source)
            i = node.index  #282 (line in Coconut source)
            return str(i)  #282 (line in Coconut source)
        if _coconut.isinstance(node, Label):  #283 (line in Coconut source)
            name = node.name  #283 (line in Coconut source)
            return show(name) if ":" in name or show(name) != f'"{name}"' else name  #283 (line in Coconut source)


        # Running tests:


        raise _coconut.NotImplementedError  #280 (line in Coconut source)
else:  #280 (line in Coconut source)
    @_coconut_tco  #280 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": 'Node', "return": 'str'})  #280 (line in Coconut source)
    def _show_node(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #280 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #280 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #280 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #280 (line in Coconut source)
        if not _coconut_match_check_6:  #282 (line in Coconut source)
            if _coconut_match_args_len == 1:  #282 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #282 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, ListItem):  #282 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is ListItem and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, ListItem, 'ListItem', 1)  #282 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #282 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_27[0]  #282 (line in Coconut source)
                        if not _coconut_match_kwargs:  #282 (line in Coconut source)
                            _coconut_match_check_6 = True  #282 (line in Coconut source)
            if _coconut_match_check_6:  #282 (line in Coconut source)
                i = _coconut_match_set_name_i  #282 (line in Coconut source)

                return str(i)  #282 (line in Coconut source)

        if not _coconut_match_check_6:  #283 (line in Coconut source)
            if _coconut_match_args_len == 1:  #283 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #283 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Label):  #283 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Label and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, Label, 'Label', 1)  #283 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #283 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_29[0]  #283 (line in Coconut source)
                        if not _coconut_match_kwargs:  #283 (line in Coconut source)
                            _coconut_match_check_6 = True  #283 (line in Coconut source)
            if _coconut_match_check_6:  #283 (line in Coconut source)
                name = _coconut_match_set_name_name  #283 (line in Coconut source)

                if ":" in name or show(name) != f'"{name}"':  #283 (line in Coconut source)
                    return _coconut_tail_call_of(show)(name)  #283 (line in Coconut source)
                return name  #283 (line in Coconut source)






        if _coconut_match_check_6 is False:  #280 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_node', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)




class Counts(_coconut.NamedTuple("Counts", [("cases", 'int'), ("tried", 'int'), ("errors", 'int'), ("failures", 'int')])):  #289 (line in Coconut source)
    """
    data Counts = Counts {cases, tried, errors, failures :: Int}
    """  #292 (line in Coconut source)


    __slots__ = ()  #289 (line in Coconut source)
    _coconut_is_data = True  #289 (line in Coconut source)
    __match_args__ = ('cases', 'tried', 'errors', 'failures')  #289 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #289 (line in Coconut source)
    def __eq__(self, other):  #289 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #289 (line in Coconut source)
    def __hash__(self):  #289 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #289 (line in Coconut source)
    if not TYPE_CHECKING:  #289 (line in Coconut source)
        cases: int  #289 (line in Coconut source)
        tried: int  #289 (line in Coconut source)
        errors: int  #289 (line in Coconut source)
        failures: int  #289 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #289 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #289 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #289 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #289 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #289 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cases, tried, errors, failures,) = _coconut.data_field_getters(4)  #289 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #289 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cases', 'tried', 'errors', 'failures'))  #289 (line in Coconut source)

class State(_coconut.NamedTuple("State", [("path", 'Path'), ("counts", 'Counts')])):  #295 (line in Coconut source)
    """
    data State = State {path :: Path, counts :: Counts}
    """  #298 (line in Coconut source)


    __slots__ = ()  #295 (line in Coconut source)
    _coconut_is_data = True  #295 (line in Coconut source)
    __match_args__ = ('path', 'counts')  #295 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #295 (line in Coconut source)
    def __eq__(self, other):  #295 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #295 (line in Coconut source)
    def __hash__(self):  #295 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #295 (line in Coconut source)
    if not TYPE_CHECKING:  #295 (line in Coconut source)
        path: Path  #295 (line in Coconut source)
        counts: Counts  #295 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #295 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #295 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #295 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #295 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #295 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, counts,) = _coconut.data_field_getters(2)  #295 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #295 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'counts'))  #295 (line in Coconut source)

def showCounts(done: Counts) -> str:  #301 (line in Coconut source)
    """
    showCounts :: Counts -> String
    """  #304 (line in Coconut source)
    return f"Cases: {done.cases}  Tried: {done.tried}  Errors: {done.errors}  Failures: {done.failures}"  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCounts)  #301 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #308 (line in Coconut source)
    """
    data Result = Success | Failure (Maybe SrcLoc) String | Error (Maybe SrcLoc) String
    """  #311 (line in Coconut source)
    __slots__ = ()  #308 (line in Coconut source)
    if TYPE_CHECKING:  #308 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[Failure], _coconut.typing.Type[Error]], ...]]'  #308 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #308 (line in Coconut source)
    else:  #308 (line in Coconut source)
        _coconut_union_variants = ('Success', 'Failure', 'Error')  #308 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #308 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.collections.namedtuple("Success", ()), _coconut.union_variant):  #312 (line in Coconut source)
    __slots__ = ()  #312 (line in Coconut source)
    _coconut_is_data = True  #312 (line in Coconut source)
    __match_args__ = ()  #312 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #312 (line in Coconut source)
    def __eq__(self, other):  #312 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #312 (line in Coconut source)
    def __hash__(self):  #312 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #312 (line in Coconut source)
    if not TYPE_CHECKING:  #312 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #312 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #312 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #312 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #312 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #312 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #312 (line in Coconut source)

class Failure(_coconut_union_Result, _coconut.NamedTuple("Failure", [("msg", 'str')]), _coconut.union_variant):  #313 (line in Coconut source)
    __slots__ = ()  #313 (line in Coconut source)
    _coconut_is_data = True  #313 (line in Coconut source)
    __match_args__ = ('msg',)  #313 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #313 (line in Coconut source)
    def __eq__(self, other):  #313 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #313 (line in Coconut source)
    def __hash__(self):  #313 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #313 (line in Coconut source)
    if not TYPE_CHECKING:  #313 (line in Coconut source)
        msg: str  #313 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #313 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #313 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #313 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #313 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #313 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #313 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #313 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #313 (line in Coconut source)
class Error(_coconut_union_Result, _coconut.NamedTuple("Error", [("msg", 'str')]), _coconut.union_variant):  #314 (line in Coconut source)
    __slots__ = ()  #314 (line in Coconut source)
    _coconut_is_data = True  #314 (line in Coconut source)
    __match_args__ = ('msg',)  #314 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #314 (line in Coconut source)
    def __eq__(self, other):  #314 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #314 (line in Coconut source)
    def __hash__(self):  #314 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #314 (line in Coconut source)
    if not TYPE_CHECKING:  #314 (line in Coconut source)
        msg: str  #314 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #314 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #314 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #314 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #314 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #314 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #314 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #314 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #314 (line in Coconut source)


if TYPE_CHECKING:  #308 (line in Coconut source)
    Result = Success | Failure | Error  #308 (line in Coconut source)
else:  #308 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, Failure, Error)  #308 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #308 (line in Coconut source)
    Result = _coconut_union_Result  #308 (line in Coconut source)

@_coconut_tco  #317 (line in Coconut source)
def performTestCase(assertion: Assertion) -> IO[Result]:  #317 (line in Coconut source)
    """
    performTestCase :: Assertion -> IO Result
    -- (an asynchronous exception, such as KeyboardInterrupt, isn't caught)
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_(assertion),  #322 (line in Coconut source)
        (lambda result: _judged(result.x) if (isinstance)(result, Left) else IO(Success)))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performTestCase)  #317 (line in Coconut source)


if TYPE_CHECKING:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    def _judged(exc: BaseException) -> IO[Result]:  #327 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(AssertionError, _coconut.typing.cast(AssertionError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #329 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_4):  #329 (line in Coconut source)
            _coconut_case_exc_0 = exc  #329 (line in Coconut source)
            return IO(lambda: Failure(str(_coconut_case_exc_0)))  #329 (line in Coconut source)
        if _coconut.bool():  #332 (line in Coconut source)
            _coconut_case_exc_1 = _coconut_sentinel  #330 (line in Coconut source)
            return throwIO(_coconut_case_exc_1)  #332 (line in Coconut source)
        _coconut_case_exc_2 = _coconut_sentinel  #333 (line in Coconut source)
        return IO(lambda: Error(f"{type(_coconut_case_exc_2).__name__}: {_coconut_case_exc_2}"))  #333 (line in Coconut source)


else:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    @_coconut_match_params('0 exc', {"exc": 'BaseException', "return": 'IO[Result]'})  #327 (line in Coconut source)
    def _judged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #327 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #327 (line in Coconut source)
        if not _coconut_match_check_7:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #329 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, AssertionError):  #329 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_30  #329 (line in Coconut source)
                    if not _coconut_match_kwargs:  #329 (line in Coconut source)
                        _coconut_match_check_7 = True  #329 (line in Coconut source)
            if _coconut_match_check_7:  #329 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #329 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: Failure(str(exc)))  #329 (line in Coconut source)

        if not _coconut_match_check_7:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #330 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #330 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, (SomeAsyncException, KeyboardInterrupt, SystemExit)):  #330 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_31  #330 (line in Coconut source)
                    if not _coconut_match_kwargs:  #330 (line in Coconut source)
                        _coconut_match_check_7 = True  #330 (line in Coconut source)
            if _coconut_match_check_7:  #330 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #330 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(exc)  #332 (line in Coconut source)

        if not _coconut_match_check_7:  #333 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #333 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #333 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_32  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_7 = True  #333 (line in Coconut source)
            if _coconut_match_check_7:  #333 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #333 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: Error(f"{type(exc).__name__}: {exc}"))  #333 (line in Coconut source)



        if _coconut_match_check_7 is False:  #327 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _judged', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)




@_coconut_tco  #336 (line in Coconut source)
def performTest(  #336 (line in Coconut source)
    reportStart: _coconut.typing.Callable[[State, T.Any], IO[T.Any]],  #337 (line in Coconut source)
    reportError: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]],  #338 (line in Coconut source)
    reportFailure: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]],  #339 (line in Coconut source)
    init: T.Any,  #340 (line in Coconut source)
    t: Test  #341 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #342 (line in Coconut source)
    """
    performTest :: ReportStart us -> ReportProblem us -> ReportProblem us -> us -> Test -> IO (Counts, us)
    -- runs every test case, threading a state through the reports
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(foldlM(  #347 (line in Coconut source)
        _coconut_partial(_perform, reportStart, reportError, reportFailure),  #348 (line in Coconut source)
        (Counts(testCaseCount(t), 0, 0, 0), init),  #349 (line in Coconut source)
        _cases((), t)),  #350 (line in Coconut source)
        _none)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performTest)  #336 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def _perform(  #354 (line in Coconut source)
    reportStart: _coconut.typing.Callable[[State, T.Any], IO[T.Any]],  #355 (line in Coconut source)
    reportError: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]],  #356 (line in Coconut source)
    reportFailure: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]],  #357 (line in Coconut source)
    so_far: (_coconut.typing.Tuple[Counts, T.Any]),  #358 (line in Coconut source)
    case_: (_coconut.typing.Tuple[Path, Assertion])  #359 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #360 (line in Coconut source)
    _coconut_where_done_0, _coconut_where_us_0 = so_far  #364 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_assertion_0 = case_  #365 (line in Coconut source)
    _coconut_where_tried_0 = _coconut_where_done_0._replace(tried=_coconut_where_done_0.tried + 1)  #366 (line in Coconut source)

    @_coconut_tco  #368 (line in Coconut source)
    def _coconut_where_report_0(us2: T.Any, result: Result) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #368 (line in Coconut source)
        return _coconut_tail_call_of(_reported)(result, _coconut_where_tried_0, _coconut_where_path_0, us2, reportError, reportFailure)  #369 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_report_0, None, lambda: {"T": lambda: T, "Result": lambda: Result, "IO": lambda: IO, "_coconut": lambda: _coconut, "Counts": lambda: Counts})  #368 (line in Coconut source)


    return _coconut_tail_call_of((bind))(reportStart(State(_coconut_where_path_0, _coconut_where_done_0), _coconut_where_us_0),  #361 (line in Coconut source)
        (lambda us2: (bind)(performTestCase(_coconut_where_assertion_0), _coconut_partial(_coconut_where_report_0, us2))))  #362 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_perform)  #354 (line in Coconut source)


if TYPE_CHECKING:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def _reported(result: Result, tried: Counts, path: Path, us: T.Any, reportError: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]], reportFailure: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]]) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #372 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #372 (line in Coconut source)
            if _coconut.isinstance(result, Success) or _coconut.isinstance(result, Error) or _coconut.isinstance(result, Failure):  #372 (line in Coconut source)
                pass  #372 (line in Coconut source)
            else:  #372 (line in Coconut source)
                _coconut.match_must_be_total(result)  #372 (line in Coconut source)
        if _coconut.isinstance(result, Success):  #381 (line in Coconut source)
            return IO(lambda: (tried, us))  #381 (line in Coconut source)
        if _coconut.isinstance(result, Error):  #382 (line in Coconut source)
            _coconut_case_msg_0 = result.msg  #383 (line in Coconut source)
            _coconut_where_new_0 = tried._replace(errors=tried.errors + 1)  #385 (line in Coconut source)
            return ((bind)(reportError(_coconut_case_msg_0, State(path, _coconut_where_new_0), us), (lambda x: IO(lambda: (_coconut_where_new_0, x)))))  #383 (line in Coconut source)

        if _coconut.isinstance(result, Failure):  #386 (line in Coconut source)
            _coconut_case_msg_1 = result.msg  #387 (line in Coconut source)
            _coconut_where_new_1 = tried._replace(failures=tried.failures + 1)  #389 (line in Coconut source)


            return ((bind)(reportFailure(_coconut_case_msg_1, State(path, _coconut_where_new_1), us), (lambda x: IO(lambda: (_coconut_where_new_1, x)))))  #387 (line in Coconut source)

        raise _coconut.NotImplementedError  #372 (line in Coconut source)
else:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    @_coconut_match_params('1 result, tried, path, us, reportError, reportFailure', {"result": 'Result', "tried": 'Counts', "path": 'Path', "us": 'T.Any', "reportError": '_coconut.typing.Callable[[str, State, T.Any], IO[T.Any]]', "reportFailure": '_coconut.typing.Callable[[str, State, T.Any], IO[T.Any]]', "return": 'IO[(_coconut.typing.Tuple[Counts, T.Any])]'})  #372 (line in Coconut source)
    def _reported(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #372 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #372 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #372 (line in Coconut source)
        if not _coconut_match_check_8:  #381 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("tried" not in _coconut_match_kwargs) and ("us" not in _coconut_match_kwargs):  #381 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #381 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_match_args[1]  #381 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_match_args[3]  #381 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Success):  #381 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Success and _coconut.len(_coconut_match_temp_33) == 0 else _coconut_match_data_fields(_coconut_match_temp_33, Success, 'Success', 0)  #381 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_8 = True  #381 (line in Coconut source)
            if _coconut_match_check_8:  #381 (line in Coconut source)
                tried = _coconut_match_set_name_tried  #381 (line in Coconut source)
                us = _coconut_match_set_name_us  #381 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: (tried, us))  #381 (line in Coconut source)

        if not _coconut_match_check_8:  #382 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("tried" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs) and ("us" not in _coconut_match_kwargs) and ("reportError" not in _coconut_match_kwargs):  #382 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #382 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_match_args[1]  #382 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[2]  #382 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_match_args[3]  #382 (line in Coconut source)
                _coconut_match_set_name_reportError = _coconut_match_args[4]  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Error):  #382 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is Error and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, Error, 'Error', 1)  #382 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #382 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_36[0]  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_8 = True  #382 (line in Coconut source)
            if _coconut_match_check_8:  #382 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #382 (line in Coconut source)
                tried = _coconut_match_set_name_tried  #382 (line in Coconut source)
                path = _coconut_match_set_name_path  #382 (line in Coconut source)
                us = _coconut_match_set_name_us  #382 (line in Coconut source)
                reportError = _coconut_match_set_name_reportError  #382 (line in Coconut source)

                _coconut_where_new_0 = tried._replace(errors=tried.errors + 1)  #385 (line in Coconut source)
                return _coconut_tail_call_of((bind))(reportError(msg, State(path, _coconut_where_new_0), us), (lambda x: IO(lambda: (_coconut_where_new_0, x))))  #383 (line in Coconut source)


        if not _coconut_match_check_8:  #386 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("tried" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs) and ("us" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("reportFailure" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #386 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_match_args[1]  #386 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[2]  #386 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_match_args[3]  #386 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("reportFailure")  #386 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Failure):  #386 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Failure and _coconut.len(_coconut_match_temp_37) == 1 else _coconut_match_data_fields(_coconut_match_temp_37, Failure, 'Failure', 1)  #386 (line in Coconut source)
                    _coconut_match_set_name_reportFailure = _coconut_match_temp_38  #386 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #386 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_39[0]  #386 (line in Coconut source)
                        if not _coconut_match_kwargs:  #386 (line in Coconut source)
                            _coconut_match_check_8 = True  #386 (line in Coconut source)
            if _coconut_match_check_8:  #386 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #386 (line in Coconut source)
                tried = _coconut_match_set_name_tried  #386 (line in Coconut source)
                path = _coconut_match_set_name_path  #386 (line in Coconut source)
                us = _coconut_match_set_name_us  #386 (line in Coconut source)
                reportFailure = _coconut_match_set_name_reportFailure  #386 (line in Coconut source)

                _coconut_where_new_1 = tried._replace(failures=tried.failures + 1)  #389 (line in Coconut source)


                return _coconut_tail_call_of((bind))(reportFailure(msg, State(path, _coconut_where_new_1), us), (lambda x: IO(lambda: (_coconut_where_new_1, x))))  #387 (line in Coconut source)


        if _coconut_match_check_8 is False:  #372 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reported', _coconut_match_args, _coconut_match_kwargs)  #372 (line in Coconut source)




class PutText(_coconut.NamedTuple("PutText", [("put", '_coconut.typing.Callable[[str, bool, T.Any], IO[T.Any]]'), ("init", 'T.Any')])):  #392 (line in Coconut source)
    """
    data PutText st = PutText (String -> Bool -> st -> IO st) st
    -- what to do with each line of a report, given whether it's a lasting one
    --  (rather than progress), and a state
    """  #397 (line in Coconut source)


    __slots__ = ()  #392 (line in Coconut source)
    _coconut_is_data = True  #392 (line in Coconut source)
    __match_args__ = ('put', 'init')  #392 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #392 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #392 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #392 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #392 (line in Coconut source)
    def __eq__(self, other):  #392 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #392 (line in Coconut source)
    def __hash__(self):  #392 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #392 (line in Coconut source)
    if not TYPE_CHECKING:  #392 (line in Coconut source)
        put: _coconut.typing.Callable[[str, bool, T.Any], IO[T.Any]]  #392 (line in Coconut source)
        init: T.Any  #392 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #392 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #392 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #392 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #392 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #392 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (put, init,) = _coconut.data_field_getters(2)  #392 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #392 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('put', 'init'))  #392 (line in Coconut source)

def putTextToHandle(handle: T.Any, progress: bool) -> PutText:  #400 (line in Coconut source)
    """
    putTextToHandle :: Handle -> Bool -> PutText Int
    -- writes to handle, with the progress, on one line, only if progress
    """  #404 (line in Coconut source)
    return PutText(_coconut_partial(_put_line, handle, progress), 0)  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putTextToHandle)  #400 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def _put_line(  #408 (line in Coconut source)
    handle: T.Any,  #409 (line in Coconut source)
    progress: bool,  #410 (line in Coconut source)
    line: str,  #411 (line in Coconut source)
    lasting: bool,  #412 (line in Coconut source)
    width: int  #413 (line in Coconut source)
    ) -> IO[int]:  #414 (line in Coconut source)
    # (width is that of the progress that's on the line now)
    return _coconut_tail_call_of(IO)(lambda: (  #416 (line in Coconut source)
        (handle.write("\r" + line.ljust(width) + "\n" if width else line + "\n"), 0)[1]  #417 (line in Coconut source)
        if lasting  #418 (line in Coconut source)
        else (handle.write("\r" + line.ljust(width)), handle.flush(), len(line))[  #419 (line in Coconut source)
            2  #420 (line in Coconut source)
        ] if progress  #421 (line in Coconut source)
        else width))  #422 (line in Coconut source)


#: putTextToShowS :: PutText ShowS
#: -- gathers the lasting lines
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_line)  #408 (line in Coconut source)


putTextToShowS: PutText = PutText(  #428 (line in Coconut source)
    lambda line, lasting, func: IO(lambda: (lambda s: func(line + "\n" + s)) if lasting else func),  #429 (line in Coconut source)
    ident)  #430 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #428 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def runTestText(out: PutText, t: Test) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #434 (line in Coconut source)
    """
    runTestText :: PutText st -> Test -> IO (Counts, st)
    """  #437 (line in Coconut source)
    @_coconut_tco  #438 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #438 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #438 (line in Coconut source)
        if TYPE_CHECKING:  #438 (line in Coconut source)
            _coconut_match_set_name_done = _coconut_sentinel  #438 (line in Coconut source)
            _coconut_match_set_name_us = _coconut_sentinel  #438 (line in Coconut source)
            done = _coconut_sentinel  #438 (line in Coconut source)
            us = _coconut_sentinel  #438 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #444 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #438 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #438 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((done, us))', _coconut_match_args, _coconut_match_kwargs)  #438 (line in Coconut source)
        _coconut_match_temp_40 = _coconut_match_args[0]  #438 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2)):  #438 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((done, us))', _coconut_match_args, _coconut_match_kwargs)  #438 (line in Coconut source)
        _coconut_match_set_name_done = _coconut_match_temp_40[0]  #438 (line in Coconut source)
        _coconut_match_set_name_us = _coconut_match_temp_40[1]  #438 (line in Coconut source)
        if _coconut_match_kwargs:  #438 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((done, us))', _coconut_match_args, _coconut_match_kwargs)  #438 (line in Coconut source)
        done = _coconut_match_set_name_done  #438 (line in Coconut source)
        us = _coconut_match_set_name_us  #438 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #438 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((done, us))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #438 (line in Coconut source)
        return _coconut_tail_call_of((bind))(out.put(showCounts(done), True, us), (lambda us2: IO(lambda: (done, us2))))  #444 (line in Coconut source)

    return _coconut_tail_call_of((bind))(performTest(  #438 (line in Coconut source)
        lambda state, us: out.put(showCounts(state.counts), False, us),  #439 (line in Coconut source)
        _coconut_partial(_report_problem, out, "Error:", "Error in:   "),  #440 (line in Coconut source)
        _coconut_partial(_report_problem, out, "Failure:", "Failure in: "),  #441 (line in Coconut source)
        out.init,  #442 (line in Coconut source)
        t), (_coconut_lambda_0))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTestText)  #434 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def _report_problem(  #447 (line in Coconut source)
    out: PutText,  #448 (line in Coconut source)
    bare: str,  #449 (line in Coconut source)
    titled: str,  #450 (line in Coconut source)
    msg: str,  #451 (line in Coconut source)
    state: State,  #452 (line in Coconut source)
    us: T.Any  #453 (line in Coconut source)
    ) -> IO[T.Any]:  #454 (line in Coconut source)
    return _coconut_tail_call_of(out.put)(  #455 (line in Coconut source)
        f"### {titled + showPath(state.path) if state.path else bare}\n{msg}", True, us)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report_problem)  #447 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def runTestTT(t: Test) -> IO[Counts]:  #460 (line in Coconut source)
    """
    runTestTT :: Test -> IO Counts
    -- runs t, reporting on stderr
    """  #464 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(IO(lambda: putTextToHandle(_sys.stderr, _sys.stderr.isatty())), (lambda out: runTestText(out, t))),  #465 (line in Coconut source)
        (lambda result: IO(lambda: result[0])))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTestTT)  #460 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def runTestTTAndExit(t: Test) -> IO[T.Any]:  #470 (line in Coconut source)
    """
    runTestTTAndExit :: Test -> IO ()
    -- runTestTT, and then exits, successfully if every test passed
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runTestTT(t),  #475 (line in Coconut source)
        (lambda done: exitSuccess if done.errors + done.failures == 0 else exitFailure))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTestTTAndExit)  #470 (line in Coconut source)


__all__ = [  #480 (line in Coconut source)
    "Test",  #481 (line in Coconut source)
    "label",  #482 (line in Coconut source)
    "FailureReason",  #483 (line in Coconut source)
    "Reason",  #484 (line in Coconut source)
    "ExpectedButGot",  #485 (line in Coconut source)
    "formatFailureReason",  #486 (line in Coconut source)
    "HUnitFailure",  #487 (line in Coconut source)
    "assertFailure",  #488 (line in Coconut source)
    "assertBool",  #489 (line in Coconut source)
    "assertString",  #490 (line in Coconut source)
    "assertEqual",  #491 (line in Coconut source)
    "assertionPredicate",  #492 (line in Coconut source)
    "assert_",  #493 (line in Coconut source)
    "test",  #494 (line in Coconut source)
    "testCaseCount",  #495 (line in Coconut source)
    "Node",  #496 (line in Coconut source)
    "testCasePaths",  #497 (line in Coconut source)
    "showPath",  #498 (line in Coconut source)
    "Counts",  #499 (line in Coconut source)
    "State",  #500 (line in Coconut source)
    "showCounts",  #501 (line in Coconut source)
    "Result",  #502 (line in Coconut source)
    "performTestCase",  #503 (line in Coconut source)
    "performTest",  #504 (line in Coconut source)
    "PutText",  #505 (line in Coconut source)
    "putTextToHandle",  #506 (line in Coconut source)
    "putTextToShowS",  #507 (line in Coconut source)
    "runTestText",  #508 (line in Coconut source)
    "runTestTT",  #509 (line in Coconut source)
    "runTestTTAndExit", "_coconut_op_U40_U3d_U3f", "_coconut_op_U40_U3f_U3d", "_coconut_op_U40_U3f", "_coconut_op_U7e_U3d_U3f", "_coconut_op_U7e_U3f_U3d", "_coconut_op_U7e_U3f"]  #510 (line in Coconut source)
