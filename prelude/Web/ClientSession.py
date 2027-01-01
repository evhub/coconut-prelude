#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x712459a8

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Web/ClientSession.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Web.ClientSession (the clientsession package): data that a browser keeps for a server,
in a cookie, and can neither read nor change.

    key = unIO(getDefaultKey)  # made, and saved in a file, if there isn't one yet
    cookie = encryptIO(key, b"user=7") |> unIO
    decrypt(key, cookie) == Just(b"user=7")

The data is encrypted with AES-256 as a stream, marked by Skein-MAC-512-256 as from
the server, and written in Base64. A cookie that a browser sends is still good if it's
an old one, so put when it ends into it, as the Yesod sessions made from these do.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.do_notation import do  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.io import putStrLn  #18 (line in Coconut source)
from prelude.base.types import either  #19 (line in Coconut source)
from prelude.base.types import error  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.Crypto.Cipher.AES import AES256  #20 (line in Coconut source)
from prelude.Crypto.Cipher.Types import cipherInit  #21 (line in Coconut source)
from prelude.Crypto.Cipher.Types import ctrCombine  #21 (line in Coconut source)
from prelude.Crypto.Error import throwCryptoError  #22 (line in Coconut source)
from prelude.Crypto.Random import getRandomBytes  #23 (line in Coconut source)
from prelude.Crypto.Skein import Skein_512_256  #24 (line in Coconut source)
from prelude.Crypto.Skein import SkeinCtx  #24 (line in Coconut source)
from prelude.Crypto.Skein import skeinFinalize  #24 (line in Coconut source)
from prelude.Crypto.Skein import skeinInit  #24 (line in Coconut source)
from prelude.Crypto.Skein import skeinUpdate  #24 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #27 (line in Coconut source)
from prelude.System.Directory import doesFileExist  #28 (line in Coconut source)
from prelude.System.Environment import lookupEnv  #29 (line in Coconut source)
from prelude.System.Environment import setEnv  #29 (line in Coconut source)
import prelude.Crypto.Cipher.Types as _Cipher  #30 (line in Coconut source)
import prelude.Data.ByteString as _B  #31 (line in Coconut source)
import prelude.Data.ByteString.Base64 as _Base64  #32 (line in Coconut source)


class Key(_coconut.NamedTuple("Key", [("aesKey", 'AES256'), ("macKey", 'SkeinCtx'), ("keyRaw", 'bytes')])):  #35 (line in Coconut source)
    """
    data Key
    -- what encrypts the data, what marks it (a hash that has started with the key),
    --  and the 96 bytes that both are from
    """  #40 (line in Coconut source)

    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('aesKey', 'macKey', 'keyRaw')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        aesKey: AES256  #35 (line in Coconut source)
        macKey: SkeinCtx  #35 (line in Coconut source)
        keyRaw: bytes  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (aesKey, macKey, keyRaw,) = _coconut.data_field_getters(3)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

    def __repr__(self) -> str:  #42 (line in Coconut source)
        return "<Web.ClientSession.Key>"  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  #44 (line in Coconut source)
        if TYPE_CHECKING:  #45 (line in Coconut source)
            return (_coconut.isinstance)(other, Key) and constEq(self.keyRaw, T.cast(Key, other).keyRaw)  #45 (line in Coconut source)
        else:  #45 (line in Coconut source)
            _coconut_tail_operand_0 = (_coconut.isinstance)(other, Key)  #45 (line in Coconut source)
            if not _coconut_tail_operand_0:  #45 (line in Coconut source)
                return _coconut_tail_operand_0  #45 (line in Coconut source)
            return _coconut_tail_call_of(constEq)(self.keyRaw, T.cast(Key, other).keyRaw)  #45 (line in Coconut source)



    def __ne__(self, other: object) -> bool:  #47 (line in Coconut source)
        return not self == other  #47 (line in Coconut source)


    def __hash__(self) -> int:  #49 (line in Coconut source)
        return hash(self.keyRaw)  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('aesKey', 'macKey', 'keyRaw'))  #49 (line in Coconut source)

class IV(_coconut.NamedTuple("IV", [("unIV", 'bytes')])):  #52 (line in Coconut source)
    """
    data IV
    -- 16 bytes that are different for each piece of data
    """  #56 (line in Coconut source)

    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('unIV',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        unIV: bytes  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unIV,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

    def __repr__(self) -> str:  #58 (line in Coconut source)
        return repr(self.unIV)  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unIV',))  #58 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def mkIV(b: bytes) -> Maybe[IV]:  #61 (line in Coconut source)
    """
    mkIV :: ByteString -> Maybe IV
    -- Nothing unless there are 16 bytes
    """  #65 (line in Coconut source)
    if len(b) == 16:  #66 (line in Coconut source)
        return _coconut_tail_call_of(Just)(IV(b))  #66 (line in Coconut source)
    return nothing  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkIV)  #61 (line in Coconut source)


randomIV: IO[IV] = getRandomBytes(16).__fmap__(lambda b: IV(b))  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
"""
randomIV :: IO IV
-- a new one; never use one again
"""  #73 (line in Coconut source)

defaultKeyFile = "client_session_key.aes"  #75 (line in Coconut source)
"""
defaultKeyFile :: FilePath
"""  #78 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def initKey(b: bytes) -> Either[str, Key]:  #81 (line in Coconut source)
        """
    initKey :: ByteString -> Either String Key
    -- from 96 random bytes, as randomKey's are. Never give it a password
    """  #81 (line in Coconut source)

        if len(b) == 96:  #87 (line in Coconut source)
            return Right(  #87 (line in Coconut source)
                Key(  #88 (line in Coconut source)
                    throwCryptoError(cipherInit(AES256, b[64:])),  #89 (line in Coconut source)
                    skeinInit(Skein_512_256(), b[:64]),  #90 (line in Coconut source)
                    b))  #91 (line in Coconut source)
        return Left(f"Web.ClientSession.initKey: length of {len(b)} /= 96.")  #94 (line in Coconut source)


else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('0 b', {"b": 'bytes', "return": 'Either[str, Key]'})  #81 (line in Coconut source)
    def initKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """
    initKey :: ByteString -> Either String Key
    -- from 96 random bytes, as randomKey's are. Never give it a password
    """  #81 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #87 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_0  #87 (line in Coconut source)
                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                    _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                b = _coconut_match_set_name_b  #87 (line in Coconut source)
                if len(b) == 96:  #87 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(  #87 (line in Coconut source)
                        Key(  #88 (line in Coconut source)
                            throwCryptoError(cipherInit(AES256, b[64:])),  #89 (line in Coconut source)
                            skeinInit(Skein_512_256(), b[:64]),  #90 (line in Coconut source)
                            b))  #91 (line in Coconut source)
                else:  #87 (line in Coconut source)
                    _coconut_match_check_0 = False  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #94 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_1  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                b = _coconut_match_set_name_b  #94 (line in Coconut source)

                return _coconut_tail_call_of(Left)(f"Web.ClientSession.initKey: length of {len(b)} /= 96.")  #94 (line in Coconut source)



        if _coconut_match_check_0 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def initKey', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




randomKey: IO[(_coconut.typing.Tuple[bytes, Key])] = getRandomBytes(96).__fmap__(  #97 (line in Coconut source)
    lambda b: (b, either(error, ident, initKey(b))))  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
"""
randomKey :: IO (ByteString, Key)
-- a new key, and the bytes that it's made from, to be saved
"""  #103 (line in Coconut source)


@do  #106 (line in Coconut source)
@_coconut_lazy_annotated  #107 (line in Coconut source)
async def getKey(path: str) -> IO[Key]:  #107 (line in Coconut source)
    """
    getKey :: FilePath -> IO Key
    -- from a file, which gets a new key if there isn't one in it
    """  #111 (line in Coconut source)
    saved = initKey(await _B.readFile(path)) if await doesFileExist(path) else Left("")  #112 (line in Coconut source)
    _coconut_case_match_to_0 = saved  #113 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #114 (line in Coconut source)
    if TYPE_CHECKING:  #114 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #114 (line in Coconut source)
        _coconut_match_set_name_key = _coconut.unmatched  #114 (line in Coconut source)
        key = _coconut.unmatched  #114 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #114 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #114 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_match_temp_2[0]  #114 (line in Coconut source)
            _coconut_case_match_check_0 = True  #114 (line in Coconut source)
    if _coconut_case_match_check_0:  #114 (line in Coconut source)
        key = _coconut_match_set_name_key  #114 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
        return pure(key)  #115 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #116 (line in Coconut source)
        if TYPE_CHECKING:  #116 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #116 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #116 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #116 (line in Coconut source)
                _coconut_case_match_check_0 = True  #116 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #116 (line in Coconut source)
            b, new = await randomKey  #117 (line in Coconut source)
            await _B.writeFile(path, b)  #118 (line in Coconut source)
            return pure(new)  #119 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #113 (line in Coconut source)
        if TYPE_CHECKING:  #113 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #113 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #113 (line in Coconut source)
                _coconut.match_already_handled()  #113 (line in Coconut source)
            else:  #113 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #113 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #113 (line in Coconut source)
            assert not _coconut.isinstance(saved, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #113 (line in Coconut source)


getDefaultKey: IO[Key] = getKey(defaultKeyFile)  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)
"""
getDefaultKey :: IO Key
-- getKey defaultKeyFile
"""  #126 (line in Coconut source)


@do  #129 (line in Coconut source)
@_coconut_lazy_annotated  #130 (line in Coconut source)
async def getKeyEnv(name: str) -> IO[Key]:  #130 (line in Coconut source)
    """
    getKeyEnv :: String -> IO Key
    -- from an environment variable, in Base64. If there isn't a key in it, it's set to
    --  a new one, which is also printed
    """  #135 (line in Coconut source)
    _coconut_case_match_to_1 = (await lookupEnv(name)).__fmap__(  #136 (line in Coconut source)
        lambda value: _Base64.decode(value.encode()).__bind__(initKey))  #137 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #139 (line in Coconut source)
    if TYPE_CHECKING:  #139 (line in Coconut source)
        _coconut_match_set_name_key = _coconut.unmatched  #139 (line in Coconut source)
        key = _coconut.unmatched  #139 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #139 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #139 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #139 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_5, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #139 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #139 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_6[0]  #139 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #139 (line in Coconut source)
    if _coconut_case_match_check_1:  #139 (line in Coconut source)
        key = _coconut_match_set_name_key  #139 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #139 (line in Coconut source)
        return pure(key)  #140 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #141 (line in Coconut source)
        b, new = await randomKey  #142 (line in Coconut source)
        encoded = _Base64.encode(b).decode()  #143 (line in Coconut source)
        await setEnv(name, encoded)  #144 (line in Coconut source)
        await putStrLn(f"{name}={encoded}")  #145 (line in Coconut source)
        return pure(new)  #146 (line in Coconut source)



@_coconut_tco  #149 (line in Coconut source)
def _mark(key: Key, b: bytes) -> bytes:  #149 (line in Coconut source)
    return _coconut_tail_call_of(skeinFinalize)(skeinUpdate(key.macKey, b))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mark)  #149 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def encrypt(key: Key, iv: IV, b: bytes) -> bytes:  #152 (line in Coconut source)
    """
    encrypt :: Key -> IV -> ByteString -> ByteString
    -- as Base64, which can go into a cookie
    """  #156 (line in Coconut source)
    _coconut_where_marked_0 = iv.unIV + ctrCombine(key.aesKey, _Cipher.IV(iv.unIV), b)  #158 (line in Coconut source)


    return _coconut_tail_call_of(_Base64.encode)(_mark(key, _coconut_where_marked_0) + _coconut_where_marked_0)  #157 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encrypt)  #152 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def encryptIO(key: Key, b: bytes) -> IO[bytes]:  #161 (line in Coconut source)
    """
    encryptIO :: Key -> ByteString -> IO ByteString
    -- with a random IV
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(randomIV.__fmap__)(lambda iv: encrypt(key, iv, b))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encryptIO)  #161 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def decrypt(key: Key, b: bytes) -> Maybe[bytes]:  #169 (line in Coconut source)
    """
    decrypt :: Key -> ByteString -> Maybe ByteString
    -- Nothing if it isn't something that was encrypted with the key
    """  #173 (line in Coconut source)
    _coconut_where_decoded_0 = either(const(b""), ident, _Base64.decode(b))  #179 (line in Coconut source)
    _coconut_where_mark_0, _coconut_where_marked_1 = _coconut_where_decoded_0[:32], _coconut_where_decoded_0[32:]  #180 (line in Coconut source)


    if len(_coconut_where_marked_1) >= 16 and constEq(_mark(key, _coconut_where_marked_1), _coconut_where_mark_0):  #176 (line in Coconut source)
        return _coconut_tail_call_of(Just)(ctrCombine(key.aesKey, _Cipher.IV(_coconut_where_marked_1[:16]), _coconut_where_marked_1[16:]))  #175 (line in Coconut source)
    return nothing  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decrypt)  #169 (line in Coconut source)


__all__ = [  #183 (line in Coconut source)
    "IV",  #184 (line in Coconut source)
    "Key",  #185 (line in Coconut source)
    "decrypt",  #186 (line in Coconut source)
    "defaultKeyFile",  #187 (line in Coconut source)
    "encrypt",  #188 (line in Coconut source)
    "encryptIO",  #189 (line in Coconut source)
    "getDefaultKey",  #190 (line in Coconut source)
    "getKey",  #191 (line in Coconut source)
    "getKeyEnv",  #192 (line in Coconut source)
    "initKey",  #193 (line in Coconut source)
    "mkIV",  #194 (line in Coconut source)
    "randomIV",  #195 (line in Coconut source)
    "randomKey"]  #196 (line in Coconut source)
