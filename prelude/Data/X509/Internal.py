#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9c891244

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/X509/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.X509.Internal: keys in DER, for Data.X509 and Data.X509.Memory.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import re as _re  #5 (line in Coconut source)

from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Crypto.Error import throwCryptoError  #8 (line in Coconut source)
from prelude.Crypto.PubKey import Curve448  #9 (line in Coconut source)
from prelude.Crypto.PubKey import Curve25519  #9 (line in Coconut source)
from prelude.Crypto.PubKey import Ed448  #9 (line in Coconut source)
from prelude.Crypto.PubKey import Ed25519  #9 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.PubKey.ECC.Types")  # NOQA (every curve is in a table)  #10 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Types import *  # NOQA (every curve is in a table)  #10 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every curve is in a table)  #10 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import PrivateKey  #11 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import PublicKey  #11 (line in Coconut source)
from prelude.Data.X509 import PrivKey  #12 (line in Coconut source)
from prelude.Data.X509 import PrivKeyEC  #12 (line in Coconut source)
from prelude.Data.X509 import PrivKeyEd448  #12 (line in Coconut source)
from prelude.Data.X509 import PrivKeyEd25519  #12 (line in Coconut source)
from prelude.Data.X509 import PrivKeyRSA  #12 (line in Coconut source)
from prelude.Data.X509 import PrivKeyX448  #12 (line in Coconut source)
from prelude.Data.X509 import PrivKeyX25519  #12 (line in Coconut source)
from prelude.Data.X509 import PubKey  #12 (line in Coconut source)
from prelude.Data.X509 import PubKeyEC  #12 (line in Coconut source)
from prelude.Data.X509 import PubKeyEd448  #12 (line in Coconut source)
from prelude.Data.X509 import PubKeyEd25519  #12 (line in Coconut source)
from prelude.Data.X509 import PubKeyRSA  #12 (line in Coconut source)
from prelude.Data.X509 import PubKeyUnknown  #12 (line in Coconut source)
from prelude.Data.X509 import PubKeyX448  #12 (line in Coconut source)
from prelude.Data.X509 import PubKeyX25519  #12 (line in Coconut source)


# ASN.1, in its DER encoding:


#: a tag and its contents, which are more of them if it's a sequence
if TYPE_CHECKING:  #35 (line in Coconut source)
    _Node = _coconut.TypeAliasType("_Node", '(_coconut.typing.Tuple[int, bytes])')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _Node = _coconut_type_alias('_Node', '(_coconut.typing.Tuple[int, bytes])', _coconut.globals())  #35 (line in Coconut source)


_INTEGER, _BITS, _OCTETS, _OID, _SEQUENCE = 0x02, 0x03, 0x04, 0x06, 0x30  #37 (line in Coconut source)


def _nodes(data: bytes) -> _coconut.typing.Sequence[_Node]:  #40 (line in Coconut source)
    """All of the things that are one after another."""  #41 (line in Coconut source)
    if not data:  #42 (line in Coconut source)
        return ()  #43 (line in Coconut source)
    tag, short = data[0], data[1]  #44 (line in Coconut source)
    # (a length that doesn't fit in 7 bits comes after how long it is itself)
    start = 2 + (short & 0x7f if short & 0x80 else 0)  #46 (line in Coconut source)
    size = int.from_bytes(data[2:start], "big") if short & 0x80 else short  #47 (line in Coconut source)
    if start + size > len(data) or short == 0x80:  #48 (line in Coconut source)
        raise ValueError("a key that was cut off")  #49 (line in Coconut source)
    return ((tag, data[start:start + size]), *_nodes(data[start + size:]))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nodes)  #40 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _items(data: bytes) -> _coconut.typing.Sequence[_Node]:  #53 (line in Coconut source)
    """What's in the sequence that something is."""  #54 (line in Coconut source)
    _coconut_case_match_to_0 = _nodes(data)  #55 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #56 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut.unmatched  #56 (line in Coconut source)
        contents = _coconut.unmatched  #56 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #56 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #56 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut_match_temp_0[0] == _SEQUENCE):  #56 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_0[1]  #56 (line in Coconut source)
            _coconut_case_match_check_0 = True  #56 (line in Coconut source)
    if _coconut_case_match_check_0:  #56 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #56 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #56 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((==_SEQUENCE, contents),)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #56 (line in Coconut source)
        return _coconut_tail_call_of(_nodes)(contents)  #57 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #58 (line in Coconut source)
        raise ValueError("a key that isn't a sequence")  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #53 (line in Coconut source)


def _integers(nodes: _coconut.typing.Sequence[_Node]) -> _coconut.typing.Sequence[int]:  #62 (line in Coconut source)
    return [int.from_bytes(contents, "big", signed=True)  #63 (line in Coconut source)
        for tag, contents in nodes  #64 (line in Coconut source)
        if tag == _INTEGER]  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integers)  #62 (line in Coconut source)


def _oid(contents: bytes) -> _coconut.typing.Sequence[int]:  #69 (line in Coconut source)
    """The numbers of an object identifier, which are in base 128, with a bit set on every digit but the last."""  #70 (line in Coconut source)
    numbers = [  #71 (line in Coconut source)
        reduce(lambda n, digit: n * 128 + (digit & 0x7f), part, 0)  #72 (line in Coconut source)
        for part in _re.findall(br"[\x80-\xff]*[\x00-\x7f]", contents, _re.S)]  #73 (line in Coconut source)
    first = min(numbers[0] // 40, 2)  #75 (line in Coconut source)
    return (first, numbers[0] - 40 * first, *numbers[1:])  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_oid)  #69 (line in Coconut source)


_RSA = (1, 2, 840, 113549, 1, 1, 1)  #79 (line in Coconut source)
_EC = (1, 2, 840, 10045, 2, 1)  #80 (line in Coconut source)
_X25519, _X448, _ED25519, _ED448 = ((1, 3, 101, n) for n in range(110, 114))  #81 (line in Coconut source)

_CURVES = {  #83 (line in Coconut source)
    (1, 3, 132, 0, 6): SEC_p112r1,  #84 (line in Coconut source)
    (1, 3, 132, 0, 7): SEC_p112r2,  #85 (line in Coconut source)
    (1, 3, 132, 0, 28): SEC_p128r1,  #86 (line in Coconut source)
    (1, 3, 132, 0, 29): SEC_p128r2,  #87 (line in Coconut source)
    (1, 3, 132, 0, 9): SEC_p160k1,  #88 (line in Coconut source)
    (1, 3, 132, 0, 8): SEC_p160r1,  #89 (line in Coconut source)
    (1, 3, 132, 0, 30): SEC_p160r2,  #90 (line in Coconut source)
    (1, 3, 132, 0, 31): SEC_p192k1,  #91 (line in Coconut source)
    (1, 2, 840, 10045, 3, 1, 1): SEC_p192r1,  #92 (line in Coconut source)
    (1, 3, 132, 0, 32): SEC_p224k1,  #93 (line in Coconut source)
    (1, 3, 132, 0, 33): SEC_p224r1,  #94 (line in Coconut source)
    (1, 3, 132, 0, 10): SEC_p256k1,  #95 (line in Coconut source)
    (1, 2, 840, 10045, 3, 1, 7): SEC_p256r1,  #96 (line in Coconut source)
    (1, 3, 132, 0, 34): SEC_p384r1,  #97 (line in Coconut source)
    (1, 3, 132, 0, 35): SEC_p521r1,  #98 (line in Coconut source)
    (1, 3, 132, 0, 4): SEC_t113r1,  #99 (line in Coconut source)
    (1, 3, 132, 0, 5): SEC_t113r2,  #100 (line in Coconut source)
    (1, 3, 132, 0, 22): SEC_t131r1,  #101 (line in Coconut source)
    (1, 3, 132, 0, 23): SEC_t131r2,  #102 (line in Coconut source)
    (1, 3, 132, 0, 1): SEC_t163k1,  #103 (line in Coconut source)
    (1, 3, 132, 0, 2): SEC_t163r1,  #104 (line in Coconut source)
    (1, 3, 132, 0, 15): SEC_t163r2,  #105 (line in Coconut source)
    (1, 3, 132, 0, 24): SEC_t193r1,  #106 (line in Coconut source)
    (1, 3, 132, 0, 25): SEC_t193r2,  #107 (line in Coconut source)
    (1, 3, 132, 0, 26): SEC_t233k1,  #108 (line in Coconut source)
    (1, 3, 132, 0, 27): SEC_t233r1,  #109 (line in Coconut source)
    (1, 3, 132, 0, 3): SEC_t239k1,  #110 (line in Coconut source)
    (1, 3, 132, 0, 16): SEC_t283k1,  #111 (line in Coconut source)
    (1, 3, 132, 0, 17): SEC_t283r1,  #112 (line in Coconut source)
    (1, 3, 132, 0, 36): SEC_t409k1,  #113 (line in Coconut source)
    (1, 3, 132, 0, 37): SEC_t409r1,  #114 (line in Coconut source)
    (1, 3, 132, 0, 38): SEC_t571k1,  #115 (line in Coconut source)
    (1, 3, 132, 0, 39): SEC_t571r1}  #116 (line in Coconut source)


# Keys:


@_coconut_tco  #123 (line in Coconut source)
def rsa_public(data: bytes) -> PublicKey:  #123 (line in Coconut source)
    n, e = _integers(_items(data))  #124 (line in Coconut source)
    return _coconut_tail_call_of(PublicKey)((n.bit_length() + 7) // 8, n, e)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rsa_public)  #123 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def rsa_private(data: bytes) -> PrivateKey:  #128 (line in Coconut source)
    _, n, e, d, p, q, dp, dq, qinv = _integers(_items(data))  #129 (line in Coconut source)
    return _coconut_tail_call_of(PrivateKey)(PublicKey((n.bit_length() + 7) // 8, n, e), d, p, q, dp, dq, qinv)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rsa_private)  #128 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _curve(oid: bytes) -> CurveName:  #133 (line in Coconut source)
    return _coconut_tail_call_of(_CURVES[_oid(oid)])()  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_curve)  #133 (line in Coconut source)


if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def _public_of(oid: _coconut.typing.Sequence[int], parameters: _coconut.typing.Sequence[_Node], bits: bytes) -> PubKey:  #136 (line in Coconut source)
        """A key, by its algorithm and what comes after that."""  #136 (line in Coconut source)

        if _coconut.bool():  #139 (line in Coconut source)
            return PubKeyRSA(rsa_public(bits))  #139 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parameters,)))  #140 (line in Coconut source)
        _coconut_case_item_0 = parameters  #140 (line in Coconut source)
        if _coconut.bool():  #140 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #140 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 1  #140 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #140 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #140 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #140 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #140 (line in Coconut source)
            name = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #140 (line in Coconut source)
            if _oid(name) in _CURVES:  #140 (line in Coconut source)
                return PubKeyEC(_curve(name), bits)  #141 (line in Coconut source)
        if _coconut.bool():  #142 (line in Coconut source)
            return PubKeyX25519(throwCryptoError(Curve25519.publicKey(bits)))  #142 (line in Coconut source)
        if _coconut.bool():  #143 (line in Coconut source)
            return PubKeyX448(throwCryptoError(Curve448.publicKey(bits)))  #143 (line in Coconut source)
        if _coconut.bool():  #144 (line in Coconut source)
            return PubKeyEd25519(throwCryptoError(Ed25519.publicKey(bits)))  #144 (line in Coconut source)
        if _coconut.bool():  #145 (line in Coconut source)
            return PubKeyEd448(throwCryptoError(Ed448.publicKey(bits)))  #145 (line in Coconut source)
        return PubKeyUnknown(oid, bits)  #146 (line in Coconut source)


else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params('2 oid, parameters, bits', {"oid": '_coconut.typing.Sequence[int]', "parameters": '_coconut.typing.Sequence[_Node]', "bits": 'bytes', "return": 'PubKey'})  #136 (line in Coconut source)
    def _public_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """A key, by its algorithm and what comes after that."""  #136 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #136 (line in Coconut source)
        if not _coconut_match_check_0:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("bits" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                if _coconut_match_args[0] == _RSA:  #139 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("bits")  #139 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut_match_temp_1  #139 (line in Coconut source)
                    if not _coconut_match_kwargs:  #139 (line in Coconut source)
                        _coconut_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)
                bits = _coconut_match_set_name_bits  #139 (line in Coconut source)

                return _coconut_tail_call_of(PubKeyRSA)(rsa_public(bits))  #139 (line in Coconut source)

        if not _coconut_match_check_0:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("bits" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                if _coconut_match_args[0] == _EC:  #140 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #140 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("bits")  #140 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 1):  #140 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2[0]  #140 (line in Coconut source)
                        _coconut_match_set_name_bits = _coconut_match_temp_3  #140 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2) and (_coconut_match_temp_4[0] == _OID):  #140 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_4[1]  #140 (line in Coconut source)
                            if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                _coconut_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_match_check_0:  #140 (line in Coconut source)
                name = _coconut_match_set_name_name  #140 (line in Coconut source)
                bits = _coconut_match_set_name_bits  #140 (line in Coconut source)
                if _oid(name) in _CURVES:  #140 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #140 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==_EC, [(==_OID, name)], bits if _oid(name) in _CURVES)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)

                    return _coconut_tail_call_of(PubKeyEC)(_curve(name), bits)  #141 (line in Coconut source)
                else:  #140 (line in Coconut source)
                    _coconut_match_check_0 = False  #140 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("bits" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                if _coconut_match_args[0] == _X25519:  #142 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("bits")  #142 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut_match_temp_5  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_0 = True  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)
                bits = _coconut_match_set_name_bits  #142 (line in Coconut source)

                return _coconut_tail_call_of(PubKeyX25519)(throwCryptoError(Curve25519.publicKey(bits)))  #142 (line in Coconut source)

        if not _coconut_match_check_0:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("bits" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                if _coconut_match_args[0] == _X448:  #143 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("bits")  #143 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut_match_temp_6  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_match_check_0:  #143 (line in Coconut source)
                bits = _coconut_match_set_name_bits  #143 (line in Coconut source)

                return _coconut_tail_call_of(PubKeyX448)(throwCryptoError(Curve448.publicKey(bits)))  #143 (line in Coconut source)

        if not _coconut_match_check_0:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("bits" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                if _coconut_match_args[0] == _ED25519:  #144 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("bits")  #144 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut_match_temp_7  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)
                bits = _coconut_match_set_name_bits  #144 (line in Coconut source)

                return _coconut_tail_call_of(PubKeyEd25519)(throwCryptoError(Ed25519.publicKey(bits)))  #144 (line in Coconut source)

        if not _coconut_match_check_0:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("bits" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                if _coconut_match_args[0] == _ED448:  #145 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("bits")  #145 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut_match_temp_8  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)
                bits = _coconut_match_set_name_bits  #145 (line in Coconut source)

                return _coconut_tail_call_of(PubKeyEd448)(throwCryptoError(Ed448.publicKey(bits)))  #145 (line in Coconut source)

        if not _coconut_match_check_0:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("oid" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("bits" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_set_name_oid = _coconut_match_args[0]  #146 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("bits")  #146 (line in Coconut source)
                _coconut_match_set_name_bits = _coconut_match_temp_9  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                oid = _coconut_match_set_name_oid  #146 (line in Coconut source)
                bits = _coconut_match_set_name_bits  #146 (line in Coconut source)

                return _coconut_tail_call_of(PubKeyUnknown)(oid, bits)  #146 (line in Coconut source)



        if _coconut_match_check_0 is False:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _public_of', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)




@_coconut_tco  #149 (line in Coconut source)
def any_public(data: bytes) -> PubKey:  #149 (line in Coconut source)
    """SubjectPublicKeyInfo."""  #150 (line in Coconut source)
    return _coconut_tail_call_of(_public_info)(_items(data))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any_public)  #149 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _public_info(info: _coconut.typing.Sequence[_Node]) -> PubKey:  #154 (line in Coconut source)
    (_, algorithm), (_, bits) = info  #155 (line in Coconut source)
    (_, oid), *parameters = _nodes(algorithm)  #156 (line in Coconut source)
    # (its first byte is how many bits at the end aren't used)
    return _coconut_tail_call_of(_public_of)(_oid(oid), parameters, bits[1:])  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_public_info)  #154 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _ec_private(name: bytes, data: bytes) -> PrivKey:  #161 (line in Coconut source)
    _, (_, d), *_ = _items(data)  #162 (line in Coconut source)
    return _coconut_tail_call_of(PrivKeyEC)(_curve(name), int.from_bytes(d, "big"))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ec_private)  #161 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def ec_private(data: bytes) -> PrivKey:  #166 (line in Coconut source)
    """ECPrivateKey, when it says itself which curve it's for."""  #167 (line in Coconut source)
    [name, *_] = [  #168 (line in Coconut source)
        _nodes(contents)[0][1] for tag, contents in _items(data) if tag == 0xa0]  #169 (line in Coconut source)
    return _coconut_tail_call_of(_ec_private)(name, data)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ec_private)  #166 (line in Coconut source)


if TYPE_CHECKING:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    def _private_of(oid: _coconut.typing.Sequence[int], parameters: _coconut.typing.Sequence[_Node], key: bytes) -> Maybe[PrivKey]:  #174 (line in Coconut source)

        if _coconut.bool():  #176 (line in Coconut source)
            return Just(PrivKeyRSA(rsa_private(key)))  #176 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parameters,)))  #177 (line in Coconut source)
        _coconut_case_item_3 = parameters  #177 (line in Coconut source)
        if _coconut.bool():  #177 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #177 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 1  #177 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #177 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #177 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #177 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #177 (line in Coconut source)
            name = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #177 (line in Coconut source)
            return Just(_ec_private(name, key))  #177 (line in Coconut source)
        # (these are in bytes of their own, inside of the key's bytes)
        if _coconut.bool():  #179 (line in Coconut source)
            return Just(PrivKeyX25519(throwCryptoError(Curve25519.secretKey(_nodes(key)[0][1]))))  #180 (line in Coconut source)
        if _coconut.bool():  #181 (line in Coconut source)
            return Just(PrivKeyX448(throwCryptoError(Curve448.secretKey(_nodes(key)[0][1]))))  #182 (line in Coconut source)
        if _coconut.bool():  #183 (line in Coconut source)
            return Just(PrivKeyEd25519(throwCryptoError(Ed25519.secretKey(_nodes(key)[0][1]))))  #184 (line in Coconut source)
        if _coconut.bool():  #185 (line in Coconut source)
            return Just(PrivKeyEd448(throwCryptoError(Ed448.secretKey(_nodes(key)[0][1]))))  #186 (line in Coconut source)
        return nothing  #187 (line in Coconut source)


else:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    @_coconut_match_params('2 oid, parameters, key', {"oid": '_coconut.typing.Sequence[int]', "parameters": '_coconut.typing.Sequence[_Node]', "key": 'bytes', "return": 'Maybe[PrivKey]'})  #174 (line in Coconut source)
    def _private_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #174 (line in Coconut source)
        if not _coconut_match_check_1:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("key" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                if _coconut_match_args[0] == _RSA:  #176 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("key")  #176 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_10  #176 (line in Coconut source)
                    if not _coconut_match_kwargs:  #176 (line in Coconut source)
                        _coconut_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_match_check_1:  #176 (line in Coconut source)
                key = _coconut_match_set_name_key  #176 (line in Coconut source)

                return _coconut_tail_call_of(Just)(PrivKeyRSA(rsa_private(key)))  #176 (line in Coconut source)

        if not _coconut_match_check_1:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("key" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                if _coconut_match_args[0] == _EC:  #177 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #177 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("key")  #177 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 1):  #177 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11[0]  #177 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_12  #177 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2) and (_coconut_match_temp_13[0] == _OID):  #177 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_13[1]  #177 (line in Coconut source)
                            if not _coconut_match_kwargs:  #177 (line in Coconut source)
                                _coconut_match_check_1 = True  #177 (line in Coconut source)
            if _coconut_match_check_1:  #177 (line in Coconut source)
                name = _coconut_match_set_name_name  #177 (line in Coconut source)
                key = _coconut_match_set_name_key  #177 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #177 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==_EC, [(==_OID, name)], key)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_ec_private(name, key))  #177 (line in Coconut source)


        if not _coconut_match_check_1:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("key" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                if _coconut_match_args[0] == _X25519:  #179 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("key")  #179 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_14  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_1 = True  #179 (line in Coconut source)
            if _coconut_match_check_1:  #179 (line in Coconut source)
                key = _coconut_match_set_name_key  #179 (line in Coconut source)

                return _coconut_tail_call_of(Just)(PrivKeyX25519(throwCryptoError(Curve25519.secretKey(_nodes(key)[0][1]))))  #180 (line in Coconut source)

        if not _coconut_match_check_1:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("key" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                if _coconut_match_args[0] == _X448:  #181 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("key")  #181 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_15  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_1 = True  #181 (line in Coconut source)
            if _coconut_match_check_1:  #181 (line in Coconut source)
                key = _coconut_match_set_name_key  #181 (line in Coconut source)

                return _coconut_tail_call_of(Just)(PrivKeyX448(throwCryptoError(Curve448.secretKey(_nodes(key)[0][1]))))  #182 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("key" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                if _coconut_match_args[0] == _ED25519:  #183 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("key")  #183 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_16  #183 (line in Coconut source)
                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                        _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                key = _coconut_match_set_name_key  #183 (line in Coconut source)

                return _coconut_tail_call_of(Just)(PrivKeyEd25519(throwCryptoError(Ed25519.secretKey(_nodes(key)[0][1]))))  #184 (line in Coconut source)

        if not _coconut_match_check_1:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("key" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                if _coconut_match_args[0] == _ED448:  #185 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("key")  #185 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_17  #185 (line in Coconut source)
                    if not _coconut_match_kwargs:  #185 (line in Coconut source)
                        _coconut_match_check_1 = True  #185 (line in Coconut source)
            if _coconut_match_check_1:  #185 (line in Coconut source)
                key = _coconut_match_set_name_key  #185 (line in Coconut source)

                return _coconut_tail_call_of(Just)(PrivKeyEd448(throwCryptoError(Ed448.secretKey(_nodes(key)[0][1]))))  #186 (line in Coconut source)

        if not _coconut_match_check_1:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 3:  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_1 = True  #187 (line in Coconut source)
            if _coconut_match_check_1:  #187 (line in Coconut source)

                return nothing  #187 (line in Coconut source)



        if _coconut_match_check_1 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _private_of', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)




@_coconut_tco  #190 (line in Coconut source)
def any_private(data: bytes) -> Maybe[PrivKey]:  #190 (line in Coconut source)
    """PrivateKeyInfo."""  #191 (line in Coconut source)
    _, (_, algorithm), (_, key), *_ = _items(data)  #192 (line in Coconut source)
    (_, oid), *parameters = _nodes(algorithm)  #193 (line in Coconut source)
    return _coconut_tail_call_of(_private_of)(_oid(oid), parameters, key)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any_private)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def certificate_key(data: bytes) -> PubKey:  #197 (line in Coconut source)
    """The key that a certificate is about."""  #198 (line in Coconut source)
    (_, signed), *_ = _items(data)  #199 (line in Coconut source)
    # (a version, which may be left out, is before the serial number, and the
    # key is after the algorithm, issuer, dates, and subject that follow that)
    fields = [(tag, contents) for tag, contents in _nodes(signed) if tag != 0xa0]  #202 (line in Coconut source)
    return _coconut_tail_call_of(_public_info)(_nodes(fields[5][1]))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(certificate_key)  #197 (line in Coconut source)


__all__ = [  #206 (line in Coconut source)
    "rsa_public",  #207 (line in Coconut source)
    "rsa_private",  #208 (line in Coconut source)
    "any_public",  #209 (line in Coconut source)
    "any_private",  #210 (line in Coconut source)
    "ec_private",  #211 (line in Coconut source)
    "certificate_key"]  #212 (line in Coconut source)
