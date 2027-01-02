#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x480396a8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Crypto/PubKey/ECC/ECDSA.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.PubKey.ECC.ECDSA (the crypton package): signatures with elliptic curves.

    public, private = await generate(getCurveByName(SEC_p256r1()))
    signature = await sign(private, SHA256(), message)
    verify(SHA256(), public, signature, message)

This module is meant to be imported qualified.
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



from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.show import show  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Control.Monad import guard  #17 (line in Coconut source)
from prelude.Crypto.Hash import Digest  #18 (line in Coconut source)
from prelude.Crypto.Hash import hashWith  #18 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #19 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import hashDigestSize  #19 (line in Coconut source)
from prelude.Crypto.MAC.HMAC import hmac  #20 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Prim import isPointAtInfinity  #21 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Prim import isPointInSubgroup  #21 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Prim import pointAddTwoMuls  #21 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Prim import pointBaseMul  #21 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Prim import pointCompose  #21 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Prim import pointDecompose  #21 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Prim import scalarAdd  #21 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Prim import scalarInverse  #21 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Prim import scalarMul  #21 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Types import common_curve  #32 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Types import Curve  #32 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Types import Point  #32 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Types import PointO  #32 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Types import PrivateNumber  #32 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Types import PublicPoint  #32 (line in Coconut source)
from prelude.Crypto.Random import getRandomBytes  #40 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #41 (line in Coconut source)


@deriving(Read)  #44 (line in Coconut source)
class Signature(_coconut.NamedTuple("Signature", [("sign_r", 'int'), ("sign_s", 'int')])):  #45 (line in Coconut source)
    """
    data Signature = Signature {sign_r :: Integer, sign_s :: Integer}
    """  #48 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('sign_r', 'sign_s')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        sign_r: int  #45 (line in Coconut source)
        sign_s: int  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sign_r, sign_s,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    __record_syntax__ = True  #49 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sign_r', 'sign_s'))  #49 (line in Coconut source)

@deriving(Read)  #52 (line in Coconut source)
class ExtendedSignature(_coconut.NamedTuple("ExtendedSignature", [("index", 'int'), ("parity", 'bool'), ("signature", 'Signature')])):  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
    """
    data ExtendedSignature = ExtendedSignature {index :: Integer, parity :: Bool, signature :: Signature}
    -- one that the public key can be found from
    """  #57 (line in Coconut source)
    __slots__ = ()  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
    _coconut_is_data = True  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
    __match_args__ = ('index', 'parity', 'signature')  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
    def __eq__(self, other):  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
    def __hash__(self):  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
        index: int  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
        parity: bool  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
        signature: Signature  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index, parity, signature,) = _coconut.data_field_getters(3)  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # NOQA (Haskell's name for it)  #53 (line in Coconut source)
    __record_syntax__ = True  #58 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index', 'parity', 'signature'))  #58 (line in Coconut source)

class PrivateKey(_coconut.NamedTuple("PrivateKey", [("private_curve", 'Curve'), ("private_d", 'PrivateNumber')])):  #61 (line in Coconut source)
    """
    data PrivateKey = PrivateKey {private_curve :: Curve, private_d :: PrivateNumber}
    """  #64 (line in Coconut source)

    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('private_curve', 'private_d')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        private_curve: Curve  #61 (line in Coconut source)
        private_d: PrivateNumber  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (private_curve, private_d,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

    def __show__(  #66 (line in Coconut source)
        self  #67 (line in Coconut source)
        ) -> str:  #68 (line in Coconut source)
        return f"PrivateKey {{private_curve = {show(self.private_curve)}, private_d = <secret>}}"  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __repr__(self) -> str:  #70 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('private_curve', 'private_d'))  #70 (line in Coconut source)

@deriving(Read)  #73 (line in Coconut source)
class PublicKey(_coconut.NamedTuple("PublicKey", [("public_curve", 'Curve'), ("public_q", 'PublicPoint')])):  #74 (line in Coconut source)
    """
    data PublicKey = PublicKey {public_curve :: Curve, public_q :: PublicPoint}
    """  #77 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('public_curve', 'public_q')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        public_curve: Curve  #74 (line in Coconut source)
        public_q: PublicPoint  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (public_curve, public_q,) = _coconut.data_field_getters(2)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    __record_syntax__ = True  #78 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('public_curve', 'public_q'))  #78 (line in Coconut source)

class KeyPair(_coconut.NamedTuple("KeyPair", [("curve", 'Curve'), ("point", 'PublicPoint'), ("number", 'PrivateNumber')])):  #81 (line in Coconut source)
    """
    data KeyPair = KeyPair Curve PublicPoint PrivateNumber
    """  #84 (line in Coconut source)

    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('curve', 'point', 'number')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        curve: Curve  #81 (line in Coconut source)
        point: PublicPoint  #81 (line in Coconut source)
        number: PrivateNumber  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (curve, point, number,) = _coconut.data_field_getters(3)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)

    def __show__(self) -> str:  #86 (line in Coconut source)
        return (f"KeyPair ({show(self.curve)}) ({show(self.point)}) <secret>")  #87 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __repr__(self) -> str:  #90 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #90 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('curve', 'point', 'number'))  #90 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def toPublicKey(pair: KeyPair) -> PublicKey:  #93 (line in Coconut source)
    """toPublicKey :: KeyPair -> PublicKey"""  #94 (line in Coconut source)
    return _coconut_tail_call_of(PublicKey)(pair.curve, pair.point)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPublicKey)  #93 (line in Coconut source)


def toPrivateKey(pair: KeyPair) -> PrivateKey:  #98 (line in Coconut source)
    """toPrivateKey :: KeyPair -> PrivateKey"""  #99 (line in Coconut source)
    return PrivateKey(pair.curve, pair.number)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPrivateKey)  #98 (line in Coconut source)


def _number(digest: Digest, n: int) -> int:  #103 (line in Coconut source)
    """A digest's first bits, as many as n has."""  #104 (line in Coconut source)
    return int.from_bytes(digest.digest, "big") >> max(  #105 (line in Coconut source)
        0, len(digest.digest) * 8 - n.bit_length())  #106 (line in Coconut source)


# Signing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #103 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def signExtendedDigestWith(  #113 (line in Coconut source)
    k: int,  #114 (line in Coconut source)
    key: PrivateKey,  #115 (line in Coconut source)
    digest: Digest  #116 (line in Coconut source)
    ) -> Maybe[ExtendedSignature]:  #117 (line in Coconut source)
    """
    signExtendedDigestWith :: HashAlgorithm hash => Integer -> PrivateKey -> Digest hash -> Maybe ExtendedSignature
    -- with a number that must be secret, and never be used again: two
    --  signatures with the same one give away the private key
    """  #122 (line in Coconut source)
    curve, n = key.private_curve, common_curve(key.private_curve).ecc_n  #123 (line in Coconut source)
    # (more of the same multiple, so that how long it takes doesn't tell how large k is)
    longer = k + n if (k + n).bit_length() > n.bit_length() else k + 2 * n  #125 (line in Coconut source)
    _coconut_case_match_to_0 = (  #126 (line in Coconut source)
        pointDecompose(curve, pointBaseMul(curve, longer)), scalarInverse(curve, k))  #127 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
    if TYPE_CHECKING:  #129 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #129 (line in Coconut source)
        _coconut_match_set_name_index = _coconut.unmatched  #129 (line in Coconut source)
        _coconut_match_set_name_r = _coconut.unmatched  #129 (line in Coconut source)
        _coconut_match_set_name_parity = _coconut.unmatched  #129 (line in Coconut source)
        _coconut_match_set_name_inverse = _coconut.unmatched  #129 (line in Coconut source)
        index = _coconut.unmatched  #129 (line in Coconut source)
        r = _coconut.unmatched  #129 (line in Coconut source)
        parity = _coconut.unmatched  #129 (line in Coconut source)
        inverse = _coconut.unmatched  #129 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #129 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #129 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_case_match_to_0[1]  #129 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #129 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
            if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #129 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_temp_2[0]  #129 (line in Coconut source)
                _coconut_match_set_name_inverse = _coconut_match_temp_3[0]  #129 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 3):  #129 (line in Coconut source)
                    _coconut_match_set_name_index = _coconut_match_temp_4[0]  #129 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_4[1]  #129 (line in Coconut source)
                    _coconut_match_set_name_parity = _coconut_match_temp_4[2]  #129 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #129 (line in Coconut source)
    if _coconut_case_match_check_0:  #129 (line in Coconut source)
        index = _coconut_match_set_name_index  #129 (line in Coconut source)
        r = _coconut_match_set_name_r  #129 (line in Coconut source)
        parity = _coconut_match_set_name_parity  #129 (line in Coconut source)
        inverse = _coconut_match_set_name_inverse  #129 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #129 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just((index, r, parity)), Just(inverse))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #129 (line in Coconut source)
        s = scalarMul(curve, inverse, scalarAdd(  #130 (line in Coconut source)
            curve, _number(digest, n), scalarMul(curve, r, key.private_d)))  #131 (line in Coconut source)
        if r == 0 or s == 0:  #135 (line in Coconut source)
            return nothing  #134 (line in Coconut source)
        if s <= n >> 1:  #137 (line in Coconut source)
            return _coconut_tail_call_of(Just)(ExtendedSignature(index, parity, Signature(r, s)))  #136 (line in Coconut source)
        return _coconut_tail_call_of(Just)(ExtendedSignature(index, not parity, Signature(r, n - s)))  #138 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #140 (line in Coconut source)
        return nothing  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signExtendedDigestWith)  #113 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def signDigestWith(k: int, key: PrivateKey, digest: Digest) -> Maybe[Signature]:  #144 (line in Coconut source)
    """
    signDigestWith :: HashAlgorithm hash => Integer -> PrivateKey -> Digest hash -> Maybe Signature
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(signExtendedDigestWith(k, key, digest).__fmap__)(((lambda _coconut_obj: _coconut_obj.signature) if TYPE_CHECKING else _coconut.operator.attrgetter("signature")))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signDigestWith)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def signWith(  #151 (line in Coconut source)
    k: int,  #152 (line in Coconut source)
    key: PrivateKey,  #153 (line in Coconut source)
    alg: HashAlgorithm,  #154 (line in Coconut source)
    message: ByteArrayAccess  #155 (line in Coconut source)
    ) -> Maybe[Signature]:  #156 (line in Coconut source)
    """
    signWith :: (ByteArrayAccess msg, HashAlgorithm hash) => Integer -> PrivateKey -> hash -> msg -> Maybe Signature
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(signDigestWith)(k, key, hashWith(alg, message))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signWith)  #151 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def _nonce(  #163 (line in Coconut source)
    alg: HashAlgorithm,  #164 (line in Coconut source)
    key: PrivateKey,  #165 (line in Coconut source)
    digest: Digest,  #166 (line in Coconut source)
    extra: bytes,  #167 (line in Coconut source)
    func: _coconut.typing.Callable[[int], Maybe[_coconut_typevar_A_0]]) -> _coconut_typevar_A_0:  #168 (line in Coconut source)
    """func's first answer for RFC 6979's numbers, which can't be told from random ones without the key."""  #170 (line in Coconut source)
    n = common_curve(key.private_curve).ecc_n  #171 (line in Coconut source)
    bits, size = n.bit_length(), (n.bit_length() + 7) // 8  #172 (line in Coconut source)
    seed = (  #173 (line in Coconut source)
        key.private_d.to_bytes(size, "big")  #174 (line in Coconut source)
        + (_number(digest, n) % n).to_bytes(size, "big")  #175 (line in Coconut source)
        + extra)  #176 (line in Coconut source)

    def mac(k: bytes, message: bytes) -> bytes:  #179 (line in Coconut source)
        return bytes(hmac(alg, k, message))  #179 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mac, None, lambda: {"bytes": lambda: bytes})  #179 (line in Coconut source)


    def rekeyed(k: bytes, v: bytes, message: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #181 (line in Coconut source)
        _coconut_where_new_0 = mac(k, v + message)  #183 (line in Coconut source)

        return (_coconut_where_new_0, mac(_coconut_where_new_0, v))  #182 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rekeyed, None, lambda: {"bytes": lambda: bytes, "_coconut": lambda: _coconut})  #181 (line in Coconut source)


    @_coconut_tco  #185 (line in Coconut source)
    def go(k: bytes, v: bytes) -> _coconut_typevar_A_0:  #185 (line in Coconut source)
        # (as many blocks as it takes to have enough bytes)
        def _coconut_mock_0(k, v):  # type: (...) -> _coconut.typing.Any  #185 (line in Coconut source)
            return (k, v,)  #185 (line in Coconut source)
        while True:  #185 (line in Coconut source)
            enough = list(_coconut_iter_getitem(iterate(_coconut_partial(mac, k), v), _coconut.slice(1, 1 - -size // len(v))))  #187 (line in Coconut source)
            candidate = int.from_bytes(b"".join(enough)[:size], "big") >> (8 * size - bits)  #188 (line in Coconut source)
            _coconut_case_match_to_1 = func(candidate) if 0 < candidate < n else nothing  #189 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #190 (line in Coconut source)
                _coconut_match_set_name_answer = _coconut.unmatched  #190 (line in Coconut source)
                answer = _coconut.unmatched  #190 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #190 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #190 (line in Coconut source)
                    _coconut_match_set_name_answer = _coconut_match_temp_5[0]  #190 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #190 (line in Coconut source)
            if _coconut_case_match_check_1:  #190 (line in Coconut source)
                answer = _coconut_match_set_name_answer  #190 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #190 (line in Coconut source)
                return answer  #191 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #192 (line in Coconut source)
                if TYPE_CHECKING:  #192 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #192 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #192 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #192 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #192 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #192 (line in Coconut source)
                    try:  #193 (line in Coconut source)
                        _coconut_tre_check_0 = go is _coconut_recursive_func_0  #193 (line in Coconut source)
                    except _coconut.NameError:  #193 (line in Coconut source)
                        _coconut_tre_check_0 = False  #193 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #193 (line in Coconut source)
                        (k, v,) = _coconut_mock_0(*rekeyed(k, enough[-1], b"\0"))  #193 (line in Coconut source)
                        continue  #193 (line in Coconut source)
                    else:  #193 (line in Coconut source)
                        return _coconut_tail_call_of(go)(*rekeyed(k, enough[-1], b"\0"))  #193 (line in Coconut source)


            if _coconut_case_match_check_1 is False:  #189 (line in Coconut source)
                if TYPE_CHECKING:  #189 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #189 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #189 (line in Coconut source)
                        _coconut.match_already_handled()  #189 (line in Coconut source)
                    else:  #189 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #189 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #189 (line in Coconut source)
            return None  #185 (line in Coconut source)
    _coconut_recursive_func_0 = go  #185 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"bytes": lambda: bytes, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #185 (line in Coconut source)


    length = hashDigestSize(alg)  #195 (line in Coconut source)
    return _coconut_tail_call_of(go)(  #196 (line in Coconut source)
        *rekeyed(*rekeyed(bytes(length), b"\x01" * length, b"\0" + seed), b"\x01" + seed))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonce)  #163 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #201 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def deterministicNonce(  #201 (line in Coconut source)
    alg: HashAlgorithm,  #202 (line in Coconut source)
    key: PrivateKey,  #203 (line in Coconut source)
    digest: Digest,  #204 (line in Coconut source)
    func: _coconut.typing.Callable[[int], Maybe[_coconut_typevar_A_1]]) -> _coconut_typevar_A_1:  #205 (line in Coconut source)
    """
    deterministicNonce :: (HashAlgorithm hashDRG, HashAlgorithm hashDigest) => hashDRG -> PrivateKey -> Digest hashDigest -> (Integer -> Maybe a) -> a
    -- func's first Just, for numbers that are always the same for the same key
    --  and digest (RFC 6979), for signDigestWith$(?, key, digest)
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(_nonce)(alg, key, digest, b"", func)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deterministicNonce)  #201 (line in Coconut source)


@do  #215 (line in Coconut source)
@_coconut_lazy_annotated  #216 (line in Coconut source)
async def signExtendedDigest(  #216 (line in Coconut source)
    key: PrivateKey,  #217 (line in Coconut source)
    digest: Digest  #218 (line in Coconut source)
    ) -> IO[ExtendedSignature]:  #219 (line in Coconut source)
    """
    signExtendedDigest :: (HashAlgorithm hash, MonadRandom m) => PrivateKey -> Digest hash -> m ExtendedSignature
    """  #222 (line in Coconut source)
    extra = await getRandomBytes(32)  #223 (line in Coconut source)
    return pure(_nonce(  #224 (line in Coconut source)
        digest.algorithm, key, digest, extra, _coconut_complex_partial(signExtendedDigestWith, {1: key, 2: digest}, 3, ())))  #225 (line in Coconut source)



@_coconut_tco  #229 (line in Coconut source)
def signDigest(key: PrivateKey, digest: Digest) -> IO[Signature]:  #229 (line in Coconut source)
    """
    signDigest :: (HashAlgorithm hash, MonadRandom m) => PrivateKey -> Digest hash -> m Signature
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(signExtendedDigest(key, digest).__fmap__)(((lambda _coconut_obj: _coconut_obj.signature) if TYPE_CHECKING else _coconut.operator.attrgetter("signature")))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signDigest)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def sign(  #236 (line in Coconut source)
    key: PrivateKey,  #237 (line in Coconut source)
    alg: HashAlgorithm,  #238 (line in Coconut source)
    message: ByteArrayAccess  #239 (line in Coconut source)
    ) -> IO[Signature]:  #240 (line in Coconut source)
    """
    sign :: (ByteArrayAccess msg, HashAlgorithm hash, MonadRandom m) => PrivateKey -> hash -> msg -> m Signature
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(signDigest)(key, hashWith(alg, message))  #244 (line in Coconut source)


# Checking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sign)  #236 (line in Coconut source)


if TYPE_CHECKING:  #250 (line in Coconut source)
    def verifyDigest(key: PublicKey, signature: Signature, digest: Digest) -> bool:  #250 (line in Coconut source)
        """
    verifyDigest :: HashAlgorithm hash => PublicKey -> Signature -> Digest hash -> Bool
    """  #250 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #250 (line in Coconut source)
            if _coconut.isinstance(key, PublicKey):  #250 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = key[1]  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(PointO, 0)[0] or PointO):  #250 (line in Coconut source)
                    pass  #250 (line in Coconut source)
                else:  #250 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #250 (line in Coconut source)
                    if _coconut.isinstance(signature, Signature):  #250 (line in Coconut source)
                        pass  #250 (line in Coconut source)
                    else:  #250 (line in Coconut source)
                        _coconut.match_must_be_total(signature)  #250 (line in Coconut source)
            else:  #250 (line in Coconut source)
                _coconut.match_must_be_total(key)  #250 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, PointO, 'PointO', 0)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(PointO, _coconut.typing.cast(PointO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #255 (line in Coconut source)
        if _coconut.isinstance(key, PublicKey) and _coconut.is_instance(key.public_q, _coconut_case_instance_0) and _coconut.bool():  #255 (line in Coconut source)
            return False  #255 (line in Coconut source)
        if _coconut.isinstance(key, PublicKey) and _coconut.isinstance(signature, Signature):  #256 (line in Coconut source)
            q = _coconut_sentinel  #256 (line in Coconut source)
            curve = key.public_curve  #256 (line in Coconut source)
            r = signature.sign_r  #256 (line in Coconut source)
            s = signature.sign_s  #256 (line in Coconut source)
            common = common_curve(curve)  #257 (line in Coconut source)
            n = common.ecc_n  #258 (line in Coconut source)
            if not (0 < r < n and 0 < s < n):  #259 (line in Coconut source)
                return False  #260 (line in Coconut source)
            w = pow(s, -1, n)  #261 (line in Coconut source)
            _coconut_case_match_to_2 = pointAddTwoMuls(  #262 (line in Coconut source)
                curve, _number(digest, n) * w % n, common.ecc_g, r * w % n, q)  #263 (line in Coconut source)
            _coconut_case_match_check_2 = False  # type: _coconut.bool  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #265 (line in Coconut source)
                x = _coconut.unmatched  #265 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point)):  #265 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Point, 'Point', 2)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #265 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7[0]  #265 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #265 (line in Coconut source)
            if _coconut_case_match_check_2:  #265 (line in Coconut source)
                x = _coconut_match_set_name_x  #265 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #265 (line in Coconut source)
                return x % n == r  #266 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #267 (line in Coconut source)
                return False  #268 (line in Coconut source)



            return None  #256 (line in Coconut source)
        raise _coconut.NotImplementedError  #250 (line in Coconut source)
else:  #250 (line in Coconut source)
    @_coconut_match_params('2 key, signature, digest', {"key": 'PublicKey', "signature": 'Signature', "digest": 'Digest', "return": 'bool'})  #250 (line in Coconut source)
    def verifyDigest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)
        """
    verifyDigest :: HashAlgorithm hash => PublicKey -> Signature -> Digest hash -> Bool
    """  #250 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #250 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
        if not _coconut_match_check_0:  #255 (line in Coconut source)
            if _coconut_match_args_len == 3:  #255 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, PublicKey if TYPE_CHECKING or _coconut_type(PublicKey) is _coconut_type else _coconut_checkable(PublicKey)):  #255 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, PublicKey, 'PublicKey', 2)  #255 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #255 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[1]  #255 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, PointO if TYPE_CHECKING or _coconut_type(PointO) is _coconut_type else _coconut_checkable(PointO)):  #255 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, PointO, 'PointO', 0)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #255 (line in Coconut source)
                                if not _coconut_match_kwargs:  #255 (line in Coconut source)
                                    _coconut_match_check_0 = True  #255 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #255 (line in Coconut source)
                                _coconut_match_check_0 = None  #255 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_10, PointO, 'PointO', 0, ())  #255 (line in Coconut source)
            if _coconut_match_check_0:  #255 (line in Coconut source)

                return False  #255 (line in Coconut source)

        if not _coconut_match_check_0:  #256 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("digest" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #256 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #256 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("digest")  #256 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_12, PublicKey if TYPE_CHECKING or _coconut_type(PublicKey) is _coconut_type else _coconut_checkable(PublicKey))) and (_coconut.isinstance(_coconut_match_temp_13, Signature if TYPE_CHECKING or _coconut_type(Signature) is _coconut_type else _coconut_checkable(Signature))):  #256 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_12, PublicKey, 'PublicKey', 2)  #256 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_13, Signature, 'Signature', 2)  #256 (line in Coconut source)
                    _coconut_match_set_name_digest = _coconut_match_temp_14  #256 (line in Coconut source)
                    if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #256 (line in Coconut source)
                        _coconut_match_set_name_curve = _coconut_match_temp_15[0]  #256 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_15[1]  #256 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_16[0]  #256 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_16[1]  #256 (line in Coconut source)
                        if not _coconut_match_kwargs:  #256 (line in Coconut source)
                            _coconut_match_check_0 = True  #256 (line in Coconut source)
            if _coconut_match_check_0:  #256 (line in Coconut source)
                curve = _coconut_match_set_name_curve  #256 (line in Coconut source)
                q = _coconut_match_set_name_q  #256 (line in Coconut source)
                r = _coconut_match_set_name_r  #256 (line in Coconut source)
                s = _coconut_match_set_name_s  #256 (line in Coconut source)
                digest = _coconut_match_set_name_digest  #256 (line in Coconut source)

                common = common_curve(curve)  #257 (line in Coconut source)
                n = common.ecc_n  #258 (line in Coconut source)
                if not (0 < r < n and 0 < s < n):  #259 (line in Coconut source)
                    return False  #260 (line in Coconut source)
                w = pow(s, -1, n)  #261 (line in Coconut source)
                _coconut_case_match_to_2 = pointAddTwoMuls(  #262 (line in Coconut source)
                    curve, _number(digest, n) * w % n, common.ecc_g, r * w % n, q)  #263 (line in Coconut source)
                _coconut_case_match_check_2 = False  # type: _coconut.bool  #265 (line in Coconut source)
                if TYPE_CHECKING:  #265 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #265 (line in Coconut source)
                    x = _coconut.unmatched  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point)):  #265 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Point, 'Point', 2)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #265 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #265 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #265 (line in Coconut source)
                if _coconut_case_match_check_2:  #265 (line in Coconut source)
                    x = _coconut_match_set_name_x  #265 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #265 (line in Coconut source)
                    return x % n == r  #266 (line in Coconut source)
                if _coconut_case_match_check_2 is False:  #267 (line in Coconut source)
                    return False  #268 (line in Coconut source)



        if not _coconut_match_check_0:  #250 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def verifyDigest', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #250 (line in Coconut source)




@_coconut_tco  #271 (line in Coconut source)
def verify(  #271 (line in Coconut source)
    alg: HashAlgorithm,  #272 (line in Coconut source)
    key: PublicKey,  #273 (line in Coconut source)
    signature: Signature,  #274 (line in Coconut source)
    message: ByteArrayAccess  #275 (line in Coconut source)
    ) -> bool:  #276 (line in Coconut source)
    """
    verify :: (ByteArrayAccess msg, HashAlgorithm hash) => hash -> PublicKey -> Signature -> msg -> Bool
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(verifyDigest)(key, signature, hashWith(alg, message))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verify)  #271 (line in Coconut source)


@do  #283 (line in Coconut source)
@_coconut_lazy_annotated  #284 (line in Coconut source)
async def recoverDigest(  #284 (line in Coconut source)
    curve: Curve,  #285 (line in Coconut source)
    signature: ExtendedSignature,  #286 (line in Coconut source)
    digest: Digest  #287 (line in Coconut source)
    ) -> Maybe[PublicKey]:  #288 (line in Coconut source)
    """
    recoverDigest :: HashAlgorithm hash => Curve -> ExtendedSignature -> Digest hash -> Maybe PublicKey
    -- the key that it was signed with
    """  #292 (line in Coconut source)
    _coconut_match_to_0 = signature  #293 (line in Coconut source)
    _coconut_match_check_1 = False  #293 (line in Coconut source)
    if TYPE_CHECKING:  #293 (line in Coconut source)
        _coconut_match_set_name_index = _coconut.unmatched  #293 (line in Coconut source)
        _coconut_match_set_name_parity = _coconut.unmatched  #293 (line in Coconut source)
        _coconut_match_set_name_r = _coconut.unmatched  #293 (line in Coconut source)
        _coconut_match_set_name_s = _coconut.unmatched  #293 (line in Coconut source)
        index = _coconut.unmatched  #293 (line in Coconut source)
        parity = _coconut.unmatched  #293 (line in Coconut source)
        r = _coconut.unmatched  #293 (line in Coconut source)
        s = _coconut.unmatched  #293 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, ExtendedSignature if TYPE_CHECKING or _coconut_type(ExtendedSignature) is _coconut_type else _coconut_checkable(ExtendedSignature)):  #293 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_to_0, ExtendedSignature, 'ExtendedSignature', 3)  #293 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #293 (line in Coconut source)
            _coconut_match_set_name_index = _coconut_match_temp_17[0]  #293 (line in Coconut source)
            _coconut_match_set_name_parity = _coconut_match_temp_17[1]  #293 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_temp_17[2]  #293 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_18, Signature if TYPE_CHECKING or _coconut_type(Signature) is _coconut_type else _coconut_checkable(Signature)):  #293 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, Signature, 'Signature', 2)  #293 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #293 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_19[0]  #293 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_19[1]  #293 (line in Coconut source)
                    _coconut_match_check_1 = True  #293 (line in Coconut source)
    if _coconut_match_check_1:  #293 (line in Coconut source)
        index = _coconut_match_set_name_index  #293 (line in Coconut source)
        parity = _coconut_match_set_name_parity  #293 (line in Coconut source)
        r = _coconut_match_set_name_r  #293 (line in Coconut source)
        s = _coconut_match_set_name_s  #293 (line in Coconut source)
    if _coconut_match_check_1 is False:  #293 (line in Coconut source)
        raise _coconut_MatchError('ExtendedSignature(index, parity, Signature(r, s)) = signature', _coconut_match_to_0)  #293 (line in Coconut source)
    elif TYPE_CHECKING:  #293 (line in Coconut source)
        assert _coconut.isinstance(signature, ExtendedSignature)  #293 (line in Coconut source)

    common = common_curve(curve)  #294 (line in Coconut source)
    n = common.ecc_n  #295 (line in Coconut source)
    await guard(0 < r < n and 0 < s < n and index >= 0)  #296 (line in Coconut source)
    w = await scalarInverse(curve, r)  #297 (line in Coconut source)
    c = await pointCompose(curve, index, r, parity)  #298 (line in Coconut source)
    await guard(isPointInSubgroup(curve, c))  #299 (line in Coconut source)
    q = pointAddTwoMuls(  #300 (line in Coconut source)
        curve, s * w % n, c, -_number(digest, n) * w % n, common.ecc_g)  #301 (line in Coconut source)
    await guard(not isPointAtInfinity(q))  #303 (line in Coconut source)
    return pure(PublicKey(curve, q))  #304 (line in Coconut source)



@_coconut_tco  #307 (line in Coconut source)
def recover(  #307 (line in Coconut source)
    alg: HashAlgorithm,  #308 (line in Coconut source)
    curve: Curve,  #309 (line in Coconut source)
    signature: ExtendedSignature,  #310 (line in Coconut source)
    message: ByteArrayAccess  #311 (line in Coconut source)
    ) -> Maybe[PublicKey]:  #312 (line in Coconut source)
    """
    recover :: (ByteArrayAccess msg, HashAlgorithm hash) => hash -> Curve -> ExtendedSignature -> msg -> Maybe PublicKey
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(recoverDigest)(curve, signature, hashWith(alg, message))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recover)  #307 (line in Coconut source)


__all__ = [  #319 (line in Coconut source)
    "Signature",  #320 (line in Coconut source)
    "ExtendedSignature",  #321 (line in Coconut source)
    "PrivateKey",  #322 (line in Coconut source)
    "PublicKey",  #323 (line in Coconut source)
    "KeyPair",  #324 (line in Coconut source)
    "toPublicKey",  #325 (line in Coconut source)
    "toPrivateKey",  #326 (line in Coconut source)
    "signExtendedDigestWith",  #327 (line in Coconut source)
    "signDigestWith",  #328 (line in Coconut source)
    "signWith",  #329 (line in Coconut source)
    "deterministicNonce",  #330 (line in Coconut source)
    "signExtendedDigest",  #331 (line in Coconut source)
    "signDigest",  #332 (line in Coconut source)
    "sign",  #333 (line in Coconut source)
    "verifyDigest",  #334 (line in Coconut source)
    "verify",  #335 (line in Coconut source)
    "recoverDigest",  #336 (line in Coconut source)
    "recover"]  #337 (line in Coconut source)
