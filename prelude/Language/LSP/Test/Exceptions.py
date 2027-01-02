#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6940b9f2

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Language/LSP/Test/Exceptions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Test.Exceptions: how a session with a server can go wrong.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import maybe  #7 (line in Coconut source)
from prelude.Data.Aeson import encodePretty  #8 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import FromServerMessage  #9 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import LspId  #9 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import TResponseError  #9 (line in Coconut source)


@_coconut_tco  #16 (line in Coconut source)
def _json(x: T.Any) -> str:  #16 (line in Coconut source)
    return _coconut_tail_call_of(encodePretty(x).decode)()  #16 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_json)  #16 (line in Coconut source)


class SessionException(Exception):  #19 (line in Coconut source)
    """
    data SessionException = Timeout (Maybe FromServerMessage) | ...
    -- a class for each of Haskell's constructors
    """  #23 (line in Coconut source)


class Timeout(SessionException):  #26 (line in Coconut source)
    def __init__(self, last: Maybe[FromServerMessage[T.Any]]) -> None:  #27 (line in Coconut source)
        super().__init__(last)  #28 (line in Coconut source)
        self.last = last  # NOQA (an exception's field)  #29 (line in Coconut source)


    def __str__(self) -> str:  #31 (line in Coconut source)
        return ("Timed out waiting to receive a message from the server."  #32 (line in Coconut source)
            + maybe("", lambda message: f"\nLast message received:\n{_json(message)}", self.last))  #33 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #31 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #31 (line in Coconut source)

class NoContentLengthHeader(SessionException):  #37 (line in Coconut source)
    def __str__(self) -> str:  #38 (line in Coconut source)
        return "Couldn't read Content-Length header from the server."  #38 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #38 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #38 (line in Coconut source)

class UnexpectedMessage(SessionException):  #41 (line in Coconut source)
    def __init__(self, expected: str, last: _coconut.typing.Optional[FromServerMessage[T.Any]]) -> None:  #42 (line in Coconut source)
        super().__init__(expected, last)  #43 (line in Coconut source)
        self.expected = expected  # NOQA (an exception's field)  #44 (line in Coconut source)
        self.last = last  # NOQA (an exception's field)  #45 (line in Coconut source)


    def __str__(self) -> str:  #47 (line in Coconut source)
        return (f"Received an unexpected message from the server:\nWas parsing: {self.expected}\n"  #48 (line in Coconut source)
            + f"But the last message received was:\n{_json(self.last)}")  #49 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #47 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #47 (line in Coconut source)

class UnexpectedDiagnostics(SessionException):  #53 (line in Coconut source)
    def __str__(self) -> str:  #54 (line in Coconut source)
        return "Unexpectedly received diagnostics from the server."  #54 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #54 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #54 (line in Coconut source)

class IncorrectApplyEditRequest(SessionException):  #57 (line in Coconut source)
    def __str__(self) -> str:  #58 (line in Coconut source)
        return f"ApplyEditRequest didn't contain document, instead received:\n{self.args[0]}"  #59 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #59 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)

class UnexpectedResponseError(SessionException):  #62 (line in Coconut source)
    def __init__(self, lspId: _coconut.typing.Optional[LspId], problem: TResponseError[T.Any]) -> None:  #63 (line in Coconut source)
        super().__init__(lspId, problem)  #64 (line in Coconut source)
        self.lspId = lspId  # NOQA (an exception's field)  #65 (line in Coconut source)
        self.problem = problem  # NOQA (an exception's field)  #66 (line in Coconut source)


    def __str__(self) -> str:  #68 (line in Coconut source)
        return f"Received an unexpected error in a response for id {self.lspId}:\n{self.problem.message}"  #69 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #69 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #69 (line in Coconut source)

class UnexpectedServerTermination(SessionException):  #72 (line in Coconut source)
    def __str__(self) -> str:  #73 (line in Coconut source)
        return "Language server unexpectedly terminated"  #73 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #73 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #73 (line in Coconut source)

class IllegalInitSequenceMessage(SessionException):  #76 (line in Coconut source)
    def __str__(self) -> str:  #77 (line in Coconut source)
        return ("Received an illegal message between the initialize request and response:\n"  #78 (line in Coconut source)
            + _json(self.args[0]))  #79 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #77 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #77 (line in Coconut source)

class MessageSendError(SessionException):  #83 (line in Coconut source)
    def __str__(self) -> str:  #84 (line in Coconut source)
        return (f"IO exception:\n{self.args[1]}\narose while trying to send message:\n"  #85 (line in Coconut source)
            + _json(self.args[0]))  #86 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #84 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #84 (line in Coconut source)

def anySessionException(_exc: SessionException) -> bool:  #90 (line in Coconut source)
    """
    anySessionException :: Selector SessionException
    """  #93 (line in Coconut source)
    return True  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anySessionException)  #90 (line in Coconut source)


__all__ = [  #97 (line in Coconut source)
    "anySessionException",  #98 (line in Coconut source)
    "IllegalInitSequenceMessage",  #99 (line in Coconut source)
    "IncorrectApplyEditRequest",  #100 (line in Coconut source)
    "MessageSendError",  #101 (line in Coconut source)
    "NoContentLengthHeader",  #102 (line in Coconut source)
    "SessionException",  #103 (line in Coconut source)
    "Timeout",  #104 (line in Coconut source)
    "UnexpectedDiagnostics",  #105 (line in Coconut source)
    "UnexpectedMessage",  #106 (line in Coconut source)
    "UnexpectedResponseError",  #107 (line in Coconut source)
    "UnexpectedServerTermination"]  #108 (line in Coconut source)
