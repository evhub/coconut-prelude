#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x991fb61c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/Errors.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Errors: ShakeException, and the errors in the rules
or in how they're used.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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




from prelude.base.types import ErrorCall  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #8 (line in Coconut source)


class ShakeException(Exception):  #11 (line in Coconut source)
    """
    data ShakeException
    -- an exception in a rule, with what the rule was for
    """  #15 (line in Coconut source)
    __match_args__ = (  #16 (line in Coconut source)
        "shakeExceptionTarget", "shakeExceptionStack", "shakeExceptionInner")  #17 (line in Coconut source)

    def __init__(self, target: str, stack: _coconut.typing.Sequence[str], inner: BaseException) -> None:  #20 (line in Coconut source)
        super().__init__(target, stack, inner)  #21 (line in Coconut source)
        self.shakeExceptionTarget = target  # NOQA (initialization)  #22 (line in Coconut source)
        self.shakeExceptionStack = tuple(stack)  # NOQA (initialization)  #23 (line in Coconut source)
        self.shakeExceptionInner = inner  # NOQA (initialization)  #24 (line in Coconut source)
        self.__cause__ = inner  # NOQA (initialization)  #25 (line in Coconut source)


    def __str__(self) -> str:  #27 (line in Coconut source)
        return "\n".join([  #27 (line in Coconut source)
            "Error when running Shake build system:",  #28 (line in Coconut source)
            *self.shakeExceptionStack,  #29 (line in Coconut source)
            _described(self.shakeExceptionInner)])  #30 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #27 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #27 (line in Coconut source)

def _described(exc: BaseException) -> str:  #34 (line in Coconut source)
    # (the message of an ErrorCall or a user error says it all)
    return (  #36 (line in Coconut source)
        str(exc)  #37 (line in Coconut source)
        if (isinstance)(exc, (ErrorCall, OSError)) and str(exc)  #38 (line in Coconut source)
        else f"{type(exc).__name__}: {exc}")  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #34 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def errorStructured(msg: str, args: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, Maybe[str]])], hint: str) -> ErrorCall:  #43 (line in Coconut source)
    """
    errorStructured :: String -> [(String, Maybe String)] -> String -> SomeException
    """  #46 (line in Coconut source)
    _coconut_where_given_0 = [(name, value) for name, m in args for value in maybeToList(m)]  #52 (line in Coconut source)
    _coconut_where_width_0 = max((len(name) + 2 for name, _ in _coconut_where_given_0), default=0)  #53 (line in Coconut source)


    return _coconut_tail_call_of(ErrorCall)("\n".join([  #47 (line in Coconut source)
        msg + (":" if _coconut_where_given_0 else "."),  #48 (line in Coconut source)
        *(f"  {name + (':' if name else ''):<{_coconut_where_width_0}} {value}" for name, value in _coconut_where_given_0),  #49 (line in Coconut source)
        *([hint,] if hint else [])]))  #50 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorStructured)  #43 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def errorDirectoryNotFile(directory: str) -> ErrorCall:  #56 (line in Coconut source)
    return _coconut_tail_call_of(errorStructured)(  #56 (line in Coconut source)
        "Build system error - expected a file, got a directory",  #57 (line in Coconut source)
        [("Directory", Just(directory)),],  #58 (line in Coconut source)
        "Probably due to calling 'need' on a directory. Shake only permits 'need' on files.")  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorDirectoryNotFile)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def errorNoRuleToBuildType(tp: str, key: str) -> ErrorCall:  #63 (line in Coconut source)
    return _coconut_tail_call_of(errorStructured)(  #63 (line in Coconut source)
        "Build system error - no rule matches the key type",  #64 (line in Coconut source)
        [("Key type", Just(tp)), ("Key value", Just(key))],  #65 (line in Coconut source)
        "You are missing a call to addBuiltinRule (or addOracle), or your call to apply (or askOracle) has the wrong "  #66 (line in Coconut source)
        + "key type")  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorNoRuleToBuildType)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def errorRuleDefinedMultipleTimes(  #71 (line in Coconut source)
    tp: str,  #72 (line in Coconut source)
    locations: _coconut.typing.Sequence[str]  #73 (line in Coconut source)
    ) -> ErrorCall:  #74 (line in Coconut source)
    return _coconut_tail_call_of(errorStructured)(  #74 (line in Coconut source)
        "Build system error - rule defined twice at one key type", [  #75 (line in Coconut source)
            ("Key type", Just(tp)),  #77 (line in Coconut source)
            *((f"Location {i}", Just(loc)) for i, loc in enumerate(locations, 1))],  #78 (line in Coconut source)
        "You have called addBuiltinRule (or addOracle) more than once on the same key type")  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorRuleDefinedMultipleTimes)  #71 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def errorMultipleRulesMatch(  #84 (line in Coconut source)
    tp: str,  #85 (line in Coconut source)
    key: str,  #86 (line in Coconut source)
    names: _coconut.typing.Sequence[Maybe[str]]  #87 (line in Coconut source)
    ) -> ErrorCall:  #88 (line in Coconut source)
    return _coconut_tail_call_of(errorStructured)(  #88 (line in Coconut source)
        f"Build system error - key matches {'multiple' if names else 'no'} rules", [  #89 (line in Coconut source)
            ("Key type", Just(tp)),  #91 (line in Coconut source)
            ("Key value", Just(key)),  #92 (line in Coconut source)
            ("Rules matched", Just(str(len(names)))),  #93 (line in Coconut source)
            *((f"Rule {i}", name) for i, name in enumerate(names, 1))],  #94 (line in Coconut source)
        "Modify your rules so only one can produce the above key" if names  #96 (line in Coconut source)
        else "Either add a rule that produces the above key, or stop requiring the above key")  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorMultipleRulesMatch)  #84 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def errorRuleRecursion(tp: str, key: str) -> ErrorCall:  #101 (line in Coconut source)
    return _coconut_tail_call_of(errorStructured)(  #101 (line in Coconut source)
        "Build system error - recursion detected",  #102 (line in Coconut source)
        [("Key type", Just(tp)), ("Key value", Just(key))],  #103 (line in Coconut source)
        "Rules may not be recursive")  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorRuleRecursion)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def errorComplexRecursion(keys: _coconut.typing.Sequence[str]) -> ErrorCall:  #108 (line in Coconut source)
    return _coconut_tail_call_of(errorStructured)(  #108 (line in Coconut source)
        "Build system error - indirect recursion detected",  #109 (line in Coconut source)
        [(f"Key value {i}", Just(key)) for i, key in enumerate(keys, 1)],  #110 (line in Coconut source)
        "Rules may not be recursive")  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorComplexRecursion)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def errorNoApply(tp: str, key: Maybe[str], reason: str) -> ErrorCall:  #115 (line in Coconut source)
    return _coconut_tail_call_of(errorStructured)(  #115 (line in Coconut source)
        "Build system error - cannot currently introduce a dependency (e.g. calling 'apply')",  #116 (line in Coconut source)
        [("Reason", Just(reason)), ("Key type", Just(tp)), ("Key value", key)],  #117 (line in Coconut source)
        "Move the call earlier/later")  #118 (line in Coconut source)


#: errorNoHash :: SomeException
if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorNoApply)  #115 (line in Coconut source)


errorNoHash: ErrorCall = errorStructured(  #123 (line in Coconut source)
    "Cannot use shakeChange=ChangeModtime with shakeShare", [], "")  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


__all__ = [  #128 (line in Coconut source)
    "ShakeException",  #129 (line in Coconut source)
    "errorStructured",  #130 (line in Coconut source)
    "errorDirectoryNotFile",  #131 (line in Coconut source)
    "errorNoRuleToBuildType",  #132 (line in Coconut source)
    "errorRuleDefinedMultipleTimes",  #133 (line in Coconut source)
    "errorMultipleRulesMatch",  #134 (line in Coconut source)
    "errorRuleRecursion",  #135 (line in Coconut source)
    "errorComplexRecursion",  #136 (line in Coconut source)
    "errorNoApply",  #137 (line in Coconut source)
    "errorNoHash"]  #138 (line in Coconut source)
