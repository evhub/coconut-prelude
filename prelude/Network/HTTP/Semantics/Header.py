#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2353e674

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/HTTP/Semantics/Header.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Semantics.Header (the http-semantics package): header fields, as
a list and as a table of the last value of each name.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #9 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #10 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import Token  #11 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import toToken  #11 (line in Coconut source)


#: type FieldName = ByteString
if TYPE_CHECKING:  #15 (line in Coconut source)
    FieldName = _coconut.TypeAliasType("FieldName", 'bytes')  # type: _coconut.typing.TypeAlias  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    FieldName = _coconut_type_alias('FieldName', 'bytes', _coconut.globals())  #15 (line in Coconut source)

#: type FieldValue = ByteString
if TYPE_CHECKING:  #17 (line in Coconut source)
    FieldValue = _coconut.TypeAliasType("FieldValue", 'bytes')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    FieldValue = _coconut_type_alias('FieldValue', 'bytes', _coconut.globals())  #17 (line in Coconut source)

#: type ValueTable = Array Int (Maybe FieldValue)
#: -- (here, also of the names that have no number)
if TYPE_CHECKING:  #20 (line in Coconut source)
    ValueTable = _coconut.TypeAliasType("ValueTable", 'T.Mapping[CI[bytes], FieldValue]')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    ValueTable = _coconut_type_alias('ValueTable', 'T.Mapping[CI[bytes], FieldValue]', _coconut.globals())  #20 (line in Coconut source)

#: type TokenHeader = (Token, FieldValue)
if TYPE_CHECKING:  #22 (line in Coconut source)
    TokenHeader = _coconut.TypeAliasType("TokenHeader", '(_coconut.typing.Tuple[Token, FieldValue])')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    TokenHeader = _coconut_type_alias('TokenHeader', '(_coconut.typing.Tuple[Token, FieldValue])', _coconut.globals())  #22 (line in Coconut source)

#: type TokenHeaderList = [TokenHeader]
if TYPE_CHECKING:  #24 (line in Coconut source)
    TokenHeaderList = _coconut.TypeAliasType("TokenHeaderList", '_coconut.typing.Sequence[TokenHeader]')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    TokenHeaderList = _coconut_type_alias('TokenHeaderList', '_coconut.typing.Sequence[TokenHeader]', _coconut.globals())  #24 (line in Coconut source)

#: type TokenHeaderTable = (TokenHeaderList, ValueTable)
if TYPE_CHECKING:  #26 (line in Coconut source)
    TokenHeaderTable = _coconut.TypeAliasType("TokenHeaderTable", '(_coconut.typing.Tuple[TokenHeaderList, ValueTable])')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    TokenHeaderTable = _coconut_type_alias('TokenHeaderTable', '(_coconut.typing.Tuple[TokenHeaderList, ValueTable])', _coconut.globals())  #26 (line in Coconut source)



@_coconut_tco  #29 (line in Coconut source)
def getFieldValue(token: Token, table: ValueTable) -> Maybe[FieldValue]:  #29 (line in Coconut source)
    """
    getFieldValue :: Token -> ValueTable -> Maybe FieldValue
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of((_if_any))(table.get(token.tokenKey))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFieldValue)  #29 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def _if_any(x: _coconut.typing.Optional[_coconut_typevar_A_0]) -> Maybe[_coconut_typevar_A_0]:  #36 (line in Coconut source)
    if x is None:  #36 (line in Coconut source)
        return nothing  #36 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_if_any)  #36 (line in Coconut source)


def tokenHeaderTable(fields: TokenHeaderList) -> TokenHeaderTable:  #39 (line in Coconut source)
    """
    The table of a list of fields.
    """  #42 (line in Coconut source)
    return (fields, frozendict({token.tokenKey: value for token, value in fields}))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokenHeaderTable)  #39 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def toTokenHeaderTable(headers: _coconut.typing.Sequence[Header]) -> TokenHeaderTable:  #46 (line in Coconut source)
    """
    toTokenHeaderTable :: [Header] -> TokenHeaderTable
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(tokenHeaderTable)([(toToken(name.foldedCase), value) for name, value in headers])  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTokenHeaderTable)  #46 (line in Coconut source)


__all__ = [  #53 (line in Coconut source)
    "FieldName",  #54 (line in Coconut source)
    "FieldValue",  #55 (line in Coconut source)
    "getFieldValue",  #56 (line in Coconut source)
    "TokenHeader",  #57 (line in Coconut source)
    "TokenHeaderList",  #58 (line in Coconut source)
    "tokenHeaderTable",  #59 (line in Coconut source)
    "TokenHeaderTable",  #60 (line in Coconut source)
    "toTokenHeaderTable",  #61 (line in Coconut source)
    "ValueTable"]  #62 (line in Coconut source)
