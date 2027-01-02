#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb1648d56

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Crypto/JOSE/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.JOSE.Types (the jose package): bytes and numbers as JSON, in base 64.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



from prelude.base.foldable import sequenceA  #5 (line in Coconut source)
from prelude.base.types import Either  #6 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
import prelude.Data.Aeson as _A  #7 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #8 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import Base64  #9 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import Base64URLUnpadded  #9 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import convertFromBase  #9 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import convertToBase  #9 (line in Coconut source)


@_coconut_tco  #17 (line in Coconut source)
def base64url(b: ByteArrayAccess) -> str:  #17 (line in Coconut source)
    """
    base64url :: Prism' s1 s2
    -- this way, and fromBase64url the other way
    """  #21 (line in Coconut source)
    return _coconut_tail_call_of(convertToBase(Base64URLUnpadded(), b).decode)()  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(base64url)  #17 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def fromBase64url(s: str) -> Maybe[bytes]:  #25 (line in Coconut source)
    """Nothing if it has padding, for example."""  #26 (line in Coconut source)
    if not s.isascii():  #27 (line in Coconut source)
        return nothing  #28 (line in Coconut source)
    _coconut_case_match_to_0 = convertFromBase(Base64URLUnpadded(), s.encode())  #29 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        _coconut_match_set_name_b = _coconut.unmatched  #30 (line in Coconut source)
        b = _coconut.unmatched  #30 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #30 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #30 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_0[0]  #30 (line in Coconut source)
            _coconut_case_match_check_0 = True  #30 (line in Coconut source)
    if _coconut_case_match_check_0:  #30 (line in Coconut source)
        b = _coconut_match_set_name_b  #30 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #30 (line in Coconut source)
        return _coconut_tail_call_of(Just)(b)  #31 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #32 (line in Coconut source)
        return nothing  #33 (line in Coconut source)


# In JSON, where each of these reads a field's value:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromBase64url)  #25 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def octets(v: _A.Value) -> Either[str, bytes]:  #39 (line in Coconut source)
    """Base64Octets."""  #40 (line in Coconut source)
    return _coconut_tail_call_of(_A.withText)("base64url", _octets, v)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(octets)  #39 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def _octets(s: str) -> Either[str, bytes]:  #44 (line in Coconut source)
    _coconut_case_match_to_1 = fromBase64url(s)  #45 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_match_set_name_b = _coconut.unmatched  #46 (line in Coconut source)
        b = _coconut.unmatched  #46 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #46 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #46 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_1[0]  #46 (line in Coconut source)
            _coconut_case_match_check_1 = True  #46 (line in Coconut source)
    if _coconut_case_match_check_1:  #46 (line in Coconut source)
        b = _coconut_match_set_name_b  #46 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #46 (line in Coconut source)
        return _coconut_tail_call_of(Right)(b)  #47 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #48 (line in Coconut source)
        return _coconut_tail_call_of(Left)("not valid base64url")  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_octets)  #44 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def integer(v: _A.Value) -> Either[str, int]:  #52 (line in Coconut source)
    """Base64Integer."""  #53 (line in Coconut source)
    return _coconut_tail_call_of(octets(v).__fmap__)(_coconut_complex_partial(int.from_bytes, {1: "big"}, 2, ()))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integer)  #52 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def sizedInteger(size: int, v: _A.Value) -> Either[str, int]:  #57 (line in Coconut source)
    """SizedBase64Integer, which has to be this many bytes."""  #58 (line in Coconut source)
    return _coconut_tail_call_of(octets(v).__bind__)(lambda b: (  #59 (line in Coconut source)
        Right(int.from_bytes(b, "big"))  #60 (line in Coconut source)
        if len(b) == size  #61 (line in Coconut source)
        else Left(f"expected {size} octets, found {len(b)}")))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizedInteger)  #57 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def integerText(n: int) -> str:  #66 (line in Coconut source)
    return _coconut_tail_call_of(base64url)(  #66 (line in Coconut source)
        n.to_bytes(max(1, (n.bit_length() + 7) // 8), "big"))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integerText)  #66 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def sizedIntegerText(size: int, n: int) -> str:  #71 (line in Coconut source)
    return _coconut_tail_call_of(base64url)(n.to_bytes(size, "big"))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizedIntegerText)  #71 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def certificateText(certificate: bytes) -> str:  #74 (line in Coconut source)
    """Base64X509, which is in plain base 64."""  #75 (line in Coconut source)
    return _coconut_tail_call_of(convertToBase(Base64(), certificate).decode)()  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(certificateText)  #74 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def certificates(v: _A.Value) -> Either[str, _coconut.typing.Sequence[bytes]]:  #79 (line in Coconut source)
    """At least one certificate."""  #80 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #81 (line in Coconut source)
    return _coconut_tail_call_of(_A.parseJSON(_coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_0], v).__bind__)(lambda texts: (  #81 (line in Coconut source)
        sequenceA([convertFromBase(Base64(), text.encode()) for text in texts])  #82 (line in Coconut source)
        if texts  #83 (line in Coconut source)
        else Left("no certificates")))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(certificates)  #79 (line in Coconut source)


__all__ = [  #88 (line in Coconut source)
    "base64url",  #89 (line in Coconut source)
    "fromBase64url",  #90 (line in Coconut source)
    "octets",  #91 (line in Coconut source)
    "integer",  #92 (line in Coconut source)
    "sizedInteger",  #93 (line in Coconut source)
    "integerText",  #94 (line in Coconut source)
    "sizedIntegerText",  #95 (line in Coconut source)
    "certificateText",  #96 (line in Coconut source)
    "certificates"]  #97 (line in Coconut source)
