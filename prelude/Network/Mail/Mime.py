#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc9a26e09

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Network/Mail/Mime.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Mail.Mime (the mime-mail package): making emails, with attachments,
and versions of the same text in plain text and HTML.

    mail = simpleMail_(
        Address(Just("Ada"), "ada@example.com"),
        fromString("charles@example.com"),
        "The engine",
        "It works!",
    )
    renderSendMail(mail)

To send one through a server, rather than the sendmail program, see
Network.Mail.SMTP.

Unlike in Haskell, a file's name can have spaces or any other characters in
it, parts can be nested to any depth, and long lines of headers are folded.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import base64 as _base64  #20 (line in Coconut source)
import re  #21 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)
from urllib.parse import quote as _quote  #23 (line in Coconut source)

from prelude.base.classes import bind  #25 (line in Coconut source)
from prelude.base.do_notation import do  #26 (line in Coconut source)
from prelude.base.io import IO  #27 (line in Coconut source)
from prelude.base.types import error  #28 (line in Coconut source)
from prelude.base.types import Maybe  #28 (line in Coconut source)
from prelude.base.types import maybe  #28 (line in Coconut source)
from prelude.base.types import nothing  #28 (line in Coconut source)
from prelude.base.types import Unit  #28 (line in Coconut source)
from prelude.Control.Exception import ErrorCall  #29 (line in Coconut source)
from prelude.Control.Exception import throwIO  #29 (line in Coconut source)
from prelude.Control.Monad import foldM  #30 (line in Coconut source)
from prelude.Control.Monad import mapM  #30 (line in Coconut source)
from prelude.Control.Monad.State import runState  #31 (line in Coconut source)
from prelude.Control.Monad.State import State  #31 (line in Coconut source)
from prelude.Control.Monad.State import state  #31 (line in Coconut source)
from prelude.Data.ByteString import readFile  #32 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #33 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #33 (line in Coconut source)
from prelude.System.Exit import ExitCode  #34 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #34 (line in Coconut source)
from prelude.System.FilePath import takeFileName  #35 (line in Coconut source)
from prelude.System.Process.Typed import byteStringInput  #36 (line in Coconut source)
from prelude.System.Process.Typed import proc  #36 (line in Coconut source)
from prelude.System.Process.Typed import readProcess  #36 (line in Coconut source)
from prelude.System.Process.Typed import runProcess  #36 (line in Coconut source)
from prelude.System.Process.Typed import setStdin  #36 (line in Coconut source)
from prelude.System.Random import getStdRandom  #43 (line in Coconut source)
from prelude.System.Random import random  #43 (line in Coconut source)
from prelude.System.Random import randomR  #43 (line in Coconut source)


# Types:


class Boundary(_coconut.NamedTuple("Boundary", [("unBoundary", 'str')])):  #49 (line in Coconut source)
    """
    newtype Boundary = Boundary {unBoundary :: Text}
    -- what separates the parts of a message
    """  #53 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('unBoundary',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        unBoundary: str  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unBoundary,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

    @staticmethod  #55 (line in Coconut source)
    def __random__(g: T.Any) -> (_coconut.typing.Tuple[Boundary, T.Any]):  #56 (line in Coconut source)
        made, rest = randomString(10, g)  #57 (line in Coconut source)
        return (Boundary(made), rest)  #58 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    def __randomR__(  #61 (line in Coconut source)
        _bounds: T.Any,  #62 (line in Coconut source)
        g: T.Any) -> (  #63 (line in Coconut source)
        _coconut.typing.Tuple[Boundary, T.Any]):  #64 (line in Coconut source)
        return _coconut_tail_call_of(Boundary.__random__)(g)  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unBoundary',))  #61 (line in Coconut source)

class Address(_coconut.NamedTuple("Address", [("addressName", 'Maybe[str]'), ("addressEmail", 'str')])):  #67 (line in Coconut source)
    """
    data Address = Address {addressName :: Maybe Text, addressEmail :: Text}
    """  #70 (line in Coconut source)


    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('addressName', 'addressEmail')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        addressName: Maybe[str]  #67 (line in Coconut source)
        addressEmail: str  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (addressName, addressEmail,) = _coconut.data_field_getters(2)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('addressName', 'addressEmail'))  #67 (line in Coconut source)

def fromString(email: str) -> Address:  #73 (line in Coconut source)
    """
    fromString :: String -> Address
    -- one without a name, which Haskell makes out of a string literal
    """  #77 (line in Coconut source)
    return Address(nothing, email)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromString)  #73 (line in Coconut source)


class _coconut_union_Encoding(_coconut.union_base):  #81 (line in Coconut source)
    """
    data Encoding = None | Base64 | QuotedPrintableText | QuotedPrintableBinary
    -- how a part is encoded (None is NoEncoding here): Base64 is for binary data
    """  #85 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoEncoding], _coconut.typing.Type[Base64], _coconut.typing.Type[QuotedPrintableText], _coconut.typing.Type[QuotedPrintableBinary]], ...]]'  #81 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Encoding]]'  #81 (line in Coconut source)
    else:  #81 (line in Coconut source)
        _coconut_union_variants = ('NoEncoding', 'Base64', 'QuotedPrintableText', 'QuotedPrintableBinary')  #81 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Encoding = _coconut.class_named(_coconut_py_str('Encoding'))(_coconut_union_Encoding)  #81 (line in Coconut source)
class NoEncoding(_coconut_union_Encoding, _coconut.collections.namedtuple("NoEncoding", ()), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ()  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

class Base64(_coconut_union_Encoding, _coconut.collections.namedtuple("Base64", ()), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ()  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)

class QuotedPrintableText(_coconut_union_Encoding, _coconut.collections.namedtuple("QuotedPrintableText", ()), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ()  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

class QuotedPrintableBinary(_coconut_union_Encoding, _coconut.collections.namedtuple("QuotedPrintableBinary", ()), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ()  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)



if TYPE_CHECKING:  #81 (line in Coconut source)
    Encoding: _coconut.typing.TypeAlias = NoEncoding | Base64 | QuotedPrintableText | QuotedPrintableBinary  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    _coconut_union_Encoding.__union_variants__ = (NoEncoding, Base64, QuotedPrintableText, QuotedPrintableBinary)  #81 (line in Coconut source)
    _coconut_union_Encoding.__union__ = _coconut_union_Encoding  #81 (line in Coconut source)
    Encoding = _coconut_union_Encoding  #81 (line in Coconut source)

class _coconut_union_Disposition(_coconut.union_base):  #92 (line in Coconut source)
    """
    data Disposition = AttachmentDisposition Text | InlineDisposition Text | DefaultDisposition
    -- of an attachment, its file's name, and of something that's shown in a
    --  message, what HTML calls it: <img src="cid:...">
    """  #97 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    if TYPE_CHECKING:  #92 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AttachmentDisposition], _coconut.typing.Type[InlineDisposition], _coconut.typing.Type[DefaultDisposition]], ...]]'  #92 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Disposition]]'  #92 (line in Coconut source)
    else:  #92 (line in Coconut source)
        _coconut_union_variants = ('AttachmentDisposition', 'InlineDisposition', 'DefaultDisposition')  #92 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Disposition = _coconut.class_named(_coconut_py_str('Disposition'))(_coconut_union_Disposition)  #92 (line in Coconut source)
class AttachmentDisposition(_coconut_union_Disposition, _coconut.NamedTuple("AttachmentDisposition", [("name", 'str')]), _coconut.union_variant):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('name',)  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        name: str  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #98 (line in Coconut source)
class InlineDisposition(_coconut_union_Disposition, _coconut.NamedTuple("InlineDisposition", [("name", 'str')]), _coconut.union_variant):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('name',)  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        name: str  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #99 (line in Coconut source)
class DefaultDisposition(_coconut_union_Disposition, _coconut.collections.namedtuple("DefaultDisposition", ()), _coconut.union_variant):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ()  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)



#: type Headers = [(ByteString, Text)]
if TYPE_CHECKING:  #92 (line in Coconut source)
    Disposition: _coconut.typing.TypeAlias = AttachmentDisposition | InlineDisposition | DefaultDisposition  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    _coconut_union_Disposition.__union_variants__ = (AttachmentDisposition, InlineDisposition, DefaultDisposition)  #92 (line in Coconut source)
    _coconut_union_Disposition.__union__ = _coconut_union_Disposition  #92 (line in Coconut source)
    Disposition = _coconut_union_Disposition  #92 (line in Coconut source)

if TYPE_CHECKING:  #104 (line in Coconut source)
    Headers = _coconut.TypeAliasType("Headers", '_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, str])]')  # type: _coconut.typing.TypeAlias  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    Headers = _coconut_type_alias('Headers', '_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, str])]', _coconut.globals())  #104 (line in Coconut source)



class _coconut_union_PartContent(_coconut.union_base):  #107 (line in Coconut source)
    """
    data PartContent = PartContent ByteString | NestedParts [Part]
    -- (the first is Content here, as a union's name can't be a variant's)
    """  #111 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    if TYPE_CHECKING:  #107 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Content], _coconut.typing.Type[NestedParts]], ...]]'  #107 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PartContent]]'  #107 (line in Coconut source)
    else:  #107 (line in Coconut source)
        _coconut_union_variants = ('Content', 'NestedParts')  #107 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PartContent = _coconut.class_named(_coconut_py_str('PartContent'))(_coconut_union_PartContent)  #107 (line in Coconut source)
class Content(_coconut_union_PartContent, _coconut.NamedTuple("Content", [("content", 'bytes')]), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('content',)  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        content: bytes  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #112 (line in Coconut source)
class NestedParts(_coconut_union_PartContent, _coconut.NamedTuple("NestedParts", [("parts", '_coconut.typing.Sequence[Part]')]), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('parts',)  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        parts: _coconut.typing.Sequence[Part]  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts,) = _coconut.data_field_getters(1)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts',))  #113 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    PartContent: _coconut.typing.TypeAlias = Content | NestedParts  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    _coconut_union_PartContent.__union_variants__ = (Content, NestedParts)  #107 (line in Coconut source)
    _coconut_union_PartContent.__union__ = _coconut_union_PartContent  #107 (line in Coconut source)
    PartContent = _coconut_union_PartContent  #107 (line in Coconut source)

class Part(_coconut.NamedTuple("Part", [("partType", 'str'), ("partEncoding", 'Encoding'), ("partDisposition", 'Disposition'), ("partHeaders", 'Headers'), ("partContent", 'PartContent')])):  #116 (line in Coconut source)
    """
    data Part = Part {partType :: Text, partEncoding :: Encoding, partDisposition :: Disposition, partHeaders :: Headers, partContent :: PartContent}
    -- partType is the type of its content, such as "text/plain; charset=utf-8"
    """  #126 (line in Coconut source)


    #: type Alternatives = [Part]
    #: -- versions of the same thing, with the best one last
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('partType', 'partEncoding', 'partDisposition', 'partHeaders', 'partContent')  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        partType: str  #116 (line in Coconut source)
        partEncoding: Encoding  #116 (line in Coconut source)
        partDisposition: Disposition  #116 (line in Coconut source)
        partHeaders: Headers  #116 (line in Coconut source)
        partContent: PartContent  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (partType, partEncoding, partDisposition, partHeaders, partContent,) = _coconut.data_field_getters(5)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('partType', 'partEncoding', 'partDisposition', 'partHeaders', 'partContent'))  #116 (line in Coconut source)

if TYPE_CHECKING:  #131 (line in Coconut source)
    Alternatives = _coconut.TypeAliasType("Alternatives", '_coconut.typing.Sequence[Part]')  # type: _coconut.typing.TypeAlias  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    Alternatives = _coconut_type_alias('Alternatives', '_coconut.typing.Sequence[Part]', _coconut.globals())  #131 (line in Coconut source)



class Mail(_coconut.NamedTuple("Mail", [("mailFrom", 'Address'), ("mailTo", '_coconut.typing.Sequence[Address]'), ("mailCc", '_coconut.typing.Sequence[Address]'), ("mailBcc", '_coconut.typing.Sequence[Address]'), ("mailHeaders", 'Headers'), ("mailParts", '_coconut.typing.Sequence[Alternatives]')])):  #134 (line in Coconut source)
    """
    data Mail = Mail {mailFrom :: Address, mailTo :: [Address], mailCc :: [Address], mailBcc :: [Address], mailHeaders :: Headers, mailParts :: [Alternatives]}
    -- mailHeaders are the others, such as the subject, and mailParts begins
    --  with what was added last: [[attachment], [plain, html]]
    """  #146 (line in Coconut source)


    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('mailFrom', 'mailTo', 'mailCc', 'mailBcc', 'mailHeaders', 'mailParts')  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        mailFrom: Address  #134 (line in Coconut source)
        mailTo: _coconut.typing.Sequence[Address]  #134 (line in Coconut source)
        mailCc: _coconut.typing.Sequence[Address]  #134 (line in Coconut source)
        mailBcc: _coconut.typing.Sequence[Address]  #134 (line in Coconut source)
        mailHeaders: Headers  #134 (line in Coconut source)
        mailParts: _coconut.typing.Sequence[Alternatives]  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mailFrom, mailTo, mailCc, mailBcc, mailHeaders, mailParts,) = _coconut.data_field_getters(6)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    def __new__(cls,  #134 (line in Coconut source)
        mailFrom: Address,  #135 (line in Coconut source)
        mailTo: _coconut.typing.Sequence[Address]=(),  #136 (line in Coconut source)
        mailCc: _coconut.typing.Sequence[Address]=(),  #137 (line in Coconut source)
        mailBcc: _coconut.typing.Sequence[Address]=(),  #138 (line in Coconut source)
        mailHeaders: Headers=(),  #139 (line in Coconut source)
        mailParts: _coconut.typing.Sequence[Alternatives]=()):  #140 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (mailFrom, mailTo, mailCc, mailBcc, mailHeaders, mailParts))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #134 (line in Coconut source)
        _field_defaults = {"mailTo": __new__.__defaults__[0], "mailCc": __new__.__defaults__[1], "mailBcc": __new__.__defaults__[2], "mailHeaders": __new__.__defaults__[3], "mailParts": __new__.__defaults__[4]}  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mailFrom', 'mailTo', 'mailCc', 'mailBcc', 'mailHeaders', 'mailParts'))  #134 (line in Coconut source)

class _coconut_union_ImageContent(_coconut.union_base):  #149 (line in Coconut source)
    """
    data ImageContent = ImageFilePath FilePath | ImageByteString ByteString
    """  #152 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    if TYPE_CHECKING:  #149 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ImageFilePath], _coconut.typing.Type[ImageByteString]], ...]]'  #149 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ImageContent]]'  #149 (line in Coconut source)
    else:  #149 (line in Coconut source)
        _coconut_union_variants = ('ImageFilePath', 'ImageByteString')  #149 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ImageContent = _coconut.class_named(_coconut_py_str('ImageContent'))(_coconut_union_ImageContent)  #149 (line in Coconut source)
class ImageFilePath(_coconut_union_ImageContent, _coconut.NamedTuple("ImageFilePath", [("path", 'str')]), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('path',)  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        path: str  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #153 (line in Coconut source)
class ImageByteString(_coconut_union_ImageContent, _coconut.NamedTuple("ImageByteString", [("content", 'bytes')]), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('content',)  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        content: bytes  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #154 (line in Coconut source)


if TYPE_CHECKING:  #149 (line in Coconut source)
    ImageContent: _coconut.typing.TypeAlias = ImageFilePath | ImageByteString  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    _coconut_union_ImageContent.__union_variants__ = (ImageFilePath, ImageByteString)  #149 (line in Coconut source)
    _coconut_union_ImageContent.__union__ = _coconut_union_ImageContent  #149 (line in Coconut source)
    ImageContent = _coconut_union_ImageContent  #149 (line in Coconut source)

class InlineImage(_coconut.NamedTuple("InlineImage", [("imageContentType", 'str'), ("imageContent", 'ImageContent'), ("imageCID", 'str')])):  #157 (line in Coconut source)
    """
    data InlineImage = InlineImage {imageContentType :: Text, imageContent :: ImageContent, imageCID :: Text}
    """  #160 (line in Coconut source)


    # Encoding text:

    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ('imageContentType', 'imageContent', 'imageCID')  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        imageContentType: str  #157 (line in Coconut source)
        imageContent: ImageContent  #157 (line in Coconut source)
        imageCID: str  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (imageContentType, imageContent, imageCID,) = _coconut.data_field_getters(3)  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('imageContentType', 'imageContent', 'imageCID'))  #157 (line in Coconut source)

_LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"  #165 (line in Coconut source)


def randomString(size: int, g: T.Any) -> (_coconut.typing.Tuple[str, T.Any]):  #168 (line in Coconut source)
    """
    randomString :: RandomGen d => Int -> d -> (String, d)
    -- of letters and digits
    """  #172 (line in Coconut source)
    _coconut_where_found_0, _coconut_where_rest_0 = runState(mapM(state, [_coconut_partial(randomR, (0, 61)),] * size), g)  #174 (line in Coconut source)


    return ("".join(_coconut.map(_coconut_partial(_coconut.operator.getitem, _LETTERS), _coconut_where_found_0)), _coconut_where_rest_0)  #173 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomString)  #168 (line in Coconut source)


def _escaped(found: re.Match[bytes]) -> bytes:  #177 (line in Coconut source)
    return b"".join((b"=%02X" % c for c in found[0]))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped)  #177 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _escaped_line(line: bytes) -> bytes:  #180 (line in Coconut source)
    """A line where only spaces and tabs that aren't at its end are left as they are."""  #181 (line in Coconut source)
    return _coconut_tail_call_of(re.sub)(br"[^!-~ \t]|[.=]|[ \t]\Z", _escaped, line)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped_line)  #180 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _wrapped(encoded: bytes, size: int) -> _coconut.typing.Sequence[bytes]:  #185 (line in Coconut source)
    """Pieces that are at most this long, without cutting any =XX in two."""  #186 (line in Coconut source)
    return _coconut_tail_call_of(re.findall)(br"(?s).{1,%d}(?<!=)(?<!=.)" % size, encoded)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #185 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def quotedPrintable(isText: bool, content: bytes) -> Builder:  #190 (line in Coconut source)
    """
    quotedPrintable :: Bool -> ByteString -> Builder
    -- if it's text, then its lines stay lines, which end in "\\r\\n";
    --  otherwise, the ends of lines are escaped, as anything else is
    """  #195 (line in Coconut source)
    _coconut_where_lines_0 = content.replace(b"\r", b"").split(b"\n") if isText else [content,]  #199 (line in Coconut source)


    return _coconut_tail_call_of(byteString)(b"\r\n".join(  #196 (line in Coconut source)
        (b"=\r\n".join(_wrapped(_escaped_line(line), 75)) for line in _coconut_where_lines_0)))  #197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotedPrintable)  #190 (line in Coconut source)


def _encoded_words(text: str) -> bytes:  #202 (line in Coconut source)
    """
    The text for a header, whatever is in it, as words of up to 60 letters,
    so that there's room in a line of 76 for the header's name too.
    (Characters aren't cut in two, so what comes after a word can't be the
    rest of a character, which would begin with 8, 9, A, or B.)
    """  #208 (line in Coconut source)
    _coconut_where_encoded_0 = (  #210 (line in Coconut source)
        re.sub(br'[^!-~ ]|[_?="(),.:;<>@\[\\\]]', _escaped, text.encode())  #211 (line in Coconut source)
        .replace(b" ", b"_"))  #212 (line in Coconut source)
    _coconut_where_words_0 = (  #214 (line in Coconut source)
        re.findall(br"(?s).{1,48}(?<!=)(?<!=.)(?!=[89AB])", _coconut_where_encoded_0) if  #215 (line in Coconut source)
        _coconut_where_encoded_0 else [b"",])  #216 (line in Coconut source)


    return b"\n ".join((b"=?utf-8?Q?%b?=" % word for word in _coconut_where_words_0))  #209 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_words)  #202 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _sanitized(text: str) -> str:  #220 (line in Coconut source)
    """Without control characters, so that there can't be another header in it."""  #221 (line in Coconut source)
    return _coconut_tail_call_of(re.sub)(r"[\0-\x1f\x7f-\x9f]", "", text)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sanitized)  #220 (line in Coconut source)


def _header_text(text: str) -> bytes:  #225 (line in Coconut source)
    return (lambda clean: clean.encode() if clean.isascii() else _encoded_words(  #226 (line in Coconut source)
        clean))(  #227 (line in Coconut source)
        _sanitized(text))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header_text)  #225 (line in Coconut source)


def _header(name: bytes, value: bytes) -> bytes:  #231 (line in Coconut source)
    return b"%b: %b\n" % (re.sub(br"[^!-9;-~]", b"", name), value)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #231 (line in Coconut source)


def _address(address: Address) -> bytes:  #235 (line in Coconut source)
    return (maybe(  #236 (line in Coconut source)
            b"", lambda name: _encoded_words(_sanitized(name)) + b" ", address.addressName)  #237 (line in Coconut source)
        + b"<%b>" % _sanitized(address.addressEmail).encode())  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_address)  #235 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def renderAddress(address: Address) -> str:  #243 (line in Coconut source)
    """
    renderAddress :: Address -> Text
    -- for a header of your own that has an address in it
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(_address(address).decode)()  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAddress)  #243 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _addresses(name: bytes, addresses: _coconut.typing.Sequence[Address]) -> bytes:  #251 (line in Coconut source)
    if addresses:  #252 (line in Coconut source)
        return _coconut_tail_call_of(_header)(name, b",\n ".join(map(_address, addresses)))  #252 (line in Coconut source)
    return b""  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_addresses)  #251 (line in Coconut source)


def _file_name(name: str) -> str:  #255 (line in Coconut source)
    """The parameter that says what a file's name is."""  #256 (line in Coconut source)
    clean = _sanitized(name)  #257 (line in Coconut source)
    if not clean.isascii():  #258 (line in Coconut source)
        return f"filename*=UTF-8''{_quote(clean, safe='')}"  #259 (line in Coconut source)
    if re.fullmatch(r"[\w!#$%&'*+.^`{|}~-]+", clean):  #260 (line in Coconut source)
        return f"filename={clean}"  #261 (line in Coconut source)
    escaped = re.sub(r'(["\\])', r"\\\1", clean)  #262 (line in Coconut source)
    return f'filename="{escaped}"'  #263 (line in Coconut source)


# Rendering:

# A part that's been rendered: its headers, and what comes after them.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_name)  #255 (line in Coconut source)


if TYPE_CHECKING:  #269 (line in Coconut source)
    _Rendered = _coconut.TypeAliasType("_Rendered", '(_coconut.typing.Tuple[Headers, bytes])')  # type: _coconut.typing.TypeAlias  #269 (line in Coconut source)
else:  #269 (line in Coconut source)
    _Rendered = _coconut_type_alias('_Rendered', '(_coconut.typing.Tuple[Headers, bytes])', _coconut.globals())  #269 (line in Coconut source)


_boundary: State[T.Any, Boundary] = state(_coconut_partial(random, Boundary))  #271 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #271 (line in Coconut source)


def _render_headers(headers: Headers) -> bytes:  #274 (line in Coconut source)
    return b"".join(  #274 (line in Coconut source)
        (_header(name, _header_text(value)) for name, value in headers))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_headers)  #274 (line in Coconut source)


def _multipart(  #279 (line in Coconut source)
    kind: str,  #280 (line in Coconut source)
    headers: Headers,  #281 (line in Coconut source)
    parts: _coconut.typing.Sequence[_Rendered],  #282 (line in Coconut source)
    boundary: Boundary  #283 (line in Coconut source)
    ) -> _Rendered:  #284 (line in Coconut source)
    _coconut_where_mark_0 = boundary.unBoundary.encode()  #292 (line in Coconut source)
    _coconut_where_type_header_0 = (b"Content-Type", f'{kind}; boundary="{boundary.unBoundary}"')  #293 (line in Coconut source)


    return (  #285 (line in Coconut source)
        (_coconut_where_type_header_0, *headers),  #286 (line in Coconut source)
        b"\n".join(  #287 (line in Coconut source)
            (b"--%b\n%b\n%b" % (_coconut_where_mark_0, _render_headers(part_headers), body)  #288 (line in Coconut source)
            for part_headers, body in parts)  #289 (line in Coconut source)
        ) + b"\n--%b--" % _coconut_where_mark_0)  #290 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_multipart)  #279 (line in Coconut source)


if TYPE_CHECKING:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def _joined(kind: str, parts: _coconut.typing.Sequence[_Rendered]) -> State[T.Any, _Rendered]:  #296 (line in Coconut source)
        """Parts as one, in a multipart if there are several."""  #296 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #299 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 0:  #299 (line in Coconut source)
            return error(  #299 (line in Coconut source)
                "renderMail: a mail and each of its alternatives need at least one part")  #300 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #302 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 1:  #302 (line in Coconut source)
            part = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #302 (line in Coconut source)
            return State.__pure__(part)  #302 (line in Coconut source)
        return _boundary.__fmap__(_coconut_partial(_multipart, kind, (), parts))  #303 (line in Coconut source)


else:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    @_coconut_match_params('0 kind, parts', {"kind": 'str', "parts": '_coconut.typing.Sequence[_Rendered]', "return": 'State[T.Any, _Rendered]'})  #296 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)
        """Parts as one, in a multipart if there are several."""  #296 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        if not _coconut_match_check_0:  #299 (line in Coconut source)
            if not TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #299 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #299 (line in Coconut source)
                if _coconut_match_args_len == 2:  #299 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #299 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_0 = True  #299 (line in Coconut source)
                if _coconut_match_check_0:  #299 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #299 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #299 (line in Coconut source)

                    return _coconut_tail_call_of(error)(  #299 (line in Coconut source)
                        "renderMail: a mail and each of its alternatives need at least one part")  #300 (line in Coconut source)

        if not _coconut_match_check_0:  #302 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #302 (line in Coconut source)
                if _coconut_match_args_len == 2:  #302 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #302 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 1):  #302 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_1[0]  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_0 = True  #302 (line in Coconut source)
                if _coconut_match_check_0:  #302 (line in Coconut source)
                    part = _coconut_match_set_name_part  #302 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #302 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [part])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)

                    return _coconut_tail_call_of(State.__pure__)(part)  #302 (line in Coconut source)

        if not _coconut_match_check_0:  #303 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("parts" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #303 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("parts")  #303 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_2  #303 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_3  #303 (line in Coconut source)
                if not _coconut_match_kwargs:  #303 (line in Coconut source)
                    _coconut_match_check_0 = True  #303 (line in Coconut source)
            if _coconut_match_check_0:  #303 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #303 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #303 (line in Coconut source)

                return _coconut_tail_call_of(_boundary.__fmap__)(_coconut_partial(_multipart, kind, (), parts))  #303 (line in Coconut source)



        if _coconut_match_check_0 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joined', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




if TYPE_CHECKING:  #306 (line in Coconut source)
    @_coconut_tco  #306 (line in Coconut source)
    def _encoded(encoding: Encoding, content: bytes) -> bytes:  #306 (line in Coconut source)
        """Content, as an encoding has it."""  #306 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #306 (line in Coconut source)
            if _coconut.isinstance(encoding, NoEncoding) or _coconut.isinstance(encoding, Base64) or _coconut.isinstance(encoding, QuotedPrintableText) or _coconut.isinstance(encoding, QuotedPrintableBinary):  #306 (line in Coconut source)
                pass  #306 (line in Coconut source)
            else:  #306 (line in Coconut source)
                _coconut.match_must_be_total(encoding)  #306 (line in Coconut source)
        if _coconut.isinstance(encoding, NoEncoding):  #309 (line in Coconut source)
            return content  #309 (line in Coconut source)
        if _coconut.isinstance(encoding, Base64):  #310 (line in Coconut source)
            return _base64.encodebytes(content).replace(b"\n", b"\r\n")  #310 (line in Coconut source)
        if _coconut.isinstance(encoding, QuotedPrintableText):  #311 (line in Coconut source)
            return quotedPrintable(True, content).build()  #311 (line in Coconut source)
        if _coconut.isinstance(encoding, QuotedPrintableBinary):  #312 (line in Coconut source)
            return quotedPrintable(False, content).build()  #312 (line in Coconut source)


        raise _coconut.NotImplementedError  #306 (line in Coconut source)
else:  #306 (line in Coconut source)
    @_coconut_tco  #306 (line in Coconut source)
    @_coconut_match_params('1 encoding, content', {"encoding": 'Encoding', "content": 'bytes', "return": 'bytes'})  #306 (line in Coconut source)
    def _encoded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #306 (line in Coconut source)
        """Content, as an encoding has it."""  #306 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #306 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #306 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #306 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #306 (line in Coconut source)
        if not _coconut_match_check_1:  #309 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #309 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("content" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #309 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("content")  #309 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, NoEncoding):  #309 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is NoEncoding and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, NoEncoding, 'NoEncoding', 0)  #309 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_5  #309 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #309 (line in Coconut source)
                        if not _coconut_match_kwargs:  #309 (line in Coconut source)
                            _coconut_match_check_1 = True  #309 (line in Coconut source)
            if _coconut_match_check_1:  #309 (line in Coconut source)
                content = _coconut_match_set_name_content  #309 (line in Coconut source)

                return content  #309 (line in Coconut source)

        if not _coconut_match_check_1:  #310 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #310 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("content" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #310 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("content")  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Base64):  #310 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Base64 and _coconut.len(_coconut_match_temp_7) == 0 else _coconut_match_data_fields(_coconut_match_temp_7, Base64, 'Base64', 0)  #310 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_8  #310 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_1 = True  #310 (line in Coconut source)
            if _coconut_match_check_1:  #310 (line in Coconut source)
                content = _coconut_match_set_name_content  #310 (line in Coconut source)

                return _coconut_tail_call_of(_base64.encodebytes(content).replace)(b"\n", b"\r\n")  #310 (line in Coconut source)

        if not _coconut_match_check_1:  #311 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #311 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("content" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #311 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("content")  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, QuotedPrintableText):  #311 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is QuotedPrintableText and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, QuotedPrintableText, 'QuotedPrintableText', 0)  #311 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_11  #311 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_1 = True  #311 (line in Coconut source)
            if _coconut_match_check_1:  #311 (line in Coconut source)
                content = _coconut_match_set_name_content  #311 (line in Coconut source)

                return _coconut_tail_call_of(quotedPrintable(True, content).build)()  #311 (line in Coconut source)

        if not _coconut_match_check_1:  #312 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #312 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("content" in _coconut_match_kwargs)):  #312 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #312 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("content")  #312 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, QuotedPrintableBinary):  #312 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is QuotedPrintableBinary and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, QuotedPrintableBinary, 'QuotedPrintableBinary', 0)  #312 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_14  #312 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_1 = True  #312 (line in Coconut source)
            if _coconut_match_check_1:  #312 (line in Coconut source)
                content = _coconut_match_set_name_content  #312 (line in Coconut source)

                return _coconut_tail_call_of(quotedPrintable(False, content).build)()  #312 (line in Coconut source)



        if _coconut_match_check_1 is False:  #306 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _encoded', _coconut_match_args, _coconut_match_kwargs)  #306 (line in Coconut source)




if TYPE_CHECKING:  #315 (line in Coconut source)
    def _encoding_headers(encoding: Encoding) -> Headers:  #315 (line in Coconut source)

        if _coconut.isinstance(encoding, NoEncoding):  #317 (line in Coconut source)
            return ()  #317 (line in Coconut source)
        if _coconut.isinstance(encoding, Base64):  #318 (line in Coconut source)
            return ((b"Content-Transfer-Encoding", "base64"),)  #318 (line in Coconut source)
        return ((b"Content-Transfer-Encoding", "quoted-printable"),)  #319 (line in Coconut source)


else:  #315 (line in Coconut source)
    @_coconut_match_params('1 encoding', {"encoding": 'Encoding', "return": 'Headers'})  #315 (line in Coconut source)
    def _encoding_headers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #315 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #315 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #315 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #315 (line in Coconut source)
        if not _coconut_match_check_2:  #317 (line in Coconut source)
            if _coconut_match_args_len == 1:  #317 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #317 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, NoEncoding):  #317 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is NoEncoding and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, NoEncoding, 'NoEncoding', 0)  #317 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #317 (line in Coconut source)
                        if not _coconut_match_kwargs:  #317 (line in Coconut source)
                            _coconut_match_check_2 = True  #317 (line in Coconut source)
            if _coconut_match_check_2:  #317 (line in Coconut source)

                return ()  #317 (line in Coconut source)

        if not _coconut_match_check_2:  #318 (line in Coconut source)
            if _coconut_match_args_len == 1:  #318 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #318 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Base64):  #318 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Base64 and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, Base64, 'Base64', 0)  #318 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #318 (line in Coconut source)
                        if not _coconut_match_kwargs:  #318 (line in Coconut source)
                            _coconut_match_check_2 = True  #318 (line in Coconut source)
            if _coconut_match_check_2:  #318 (line in Coconut source)

                return ((b"Content-Transfer-Encoding", "base64"),)  #318 (line in Coconut source)

        if not _coconut_match_check_2:  #319 (line in Coconut source)
            if _coconut_match_args_len == 1:  #319 (line in Coconut source)
                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                    _coconut_match_check_2 = True  #319 (line in Coconut source)
            if _coconut_match_check_2:  #319 (line in Coconut source)

                return ((b"Content-Transfer-Encoding", "quoted-printable"),)  #319 (line in Coconut source)



        if _coconut_match_check_2 is False:  #315 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _encoding_headers', _coconut_match_args, _coconut_match_kwargs)  #315 (line in Coconut source)




if TYPE_CHECKING:  #322 (line in Coconut source)
    def _disposition_headers(disposition: Disposition) -> Headers:  #322 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #322 (line in Coconut source)
            if _coconut.isinstance(disposition, AttachmentDisposition) or _coconut.isinstance(disposition, InlineDisposition) or _coconut.isinstance(disposition, DefaultDisposition):  #322 (line in Coconut source)
                pass  #322 (line in Coconut source)
            else:  #322 (line in Coconut source)
                _coconut.match_must_be_total(disposition)  #322 (line in Coconut source)
        if _coconut.isinstance(disposition, AttachmentDisposition):  #324 (line in Coconut source)
            _coconut_case_name_0 = disposition.name  #324 (line in Coconut source)
            return ((b"Content-Disposition", f"attachment; {_file_name(_coconut_case_name_0)}"),)  #325 (line in Coconut source)
        if _coconut.isinstance(disposition, InlineDisposition):  #327 (line in Coconut source)
            _coconut_case_name_1 = disposition.name  #328 (line in Coconut source)
            return ((b"Content-Disposition", f"inline; {_file_name(_coconut_case_name_1)}"),  #328 (line in Coconut source)
                (b"Content-ID", f"<{_coconut_case_name_1}>"),  #329 (line in Coconut source)
                (b"Content-Location", _coconut_case_name_1))  #330 (line in Coconut source)
        if _coconut.isinstance(disposition, DefaultDisposition):  #332 (line in Coconut source)
            return ()  #332 (line in Coconut source)


        raise _coconut.NotImplementedError  #322 (line in Coconut source)
else:  #322 (line in Coconut source)
    @_coconut_match_params('1 disposition', {"disposition": 'Disposition', "return": 'Headers'})  #322 (line in Coconut source)
    def _disposition_headers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #322 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #322 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #322 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #322 (line in Coconut source)
        if not _coconut_match_check_3:  #324 (line in Coconut source)
            if _coconut_match_args_len == 1:  #324 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, AttachmentDisposition):  #324 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is AttachmentDisposition and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, AttachmentDisposition, 'AttachmentDisposition', 1)  #324 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #324 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_21[0]  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_3 = True  #324 (line in Coconut source)
            if _coconut_match_check_3:  #324 (line in Coconut source)
                name = _coconut_match_set_name_name  #324 (line in Coconut source)

                return ((b"Content-Disposition", f"attachment; {_file_name(name)}"),)  #325 (line in Coconut source)

        if not _coconut_match_check_3:  #327 (line in Coconut source)
            if _coconut_match_args_len == 1:  #327 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #327 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, InlineDisposition):  #327 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is InlineDisposition and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, InlineDisposition, 'InlineDisposition', 1)  #327 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #327 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_23[0]  #327 (line in Coconut source)
                        if not _coconut_match_kwargs:  #327 (line in Coconut source)
                            _coconut_match_check_3 = True  #327 (line in Coconut source)
            if _coconut_match_check_3:  #327 (line in Coconut source)
                name = _coconut_match_set_name_name  #327 (line in Coconut source)

                return ((b"Content-Disposition", f"inline; {_file_name(name)}"),  #328 (line in Coconut source)
                    (b"Content-ID", f"<{name}>"),  #329 (line in Coconut source)
                    (b"Content-Location", name))  #330 (line in Coconut source)

        if not _coconut_match_check_3:  #332 (line in Coconut source)
            if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, DefaultDisposition):  #332 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is DefaultDisposition and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, DefaultDisposition, 'DefaultDisposition', 0)  #332 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_3 = True  #332 (line in Coconut source)
            if _coconut_match_check_3:  #332 (line in Coconut source)

                return ()  #332 (line in Coconut source)



        if _coconut_match_check_3 is False:  #322 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _disposition_headers', _coconut_match_args, _coconut_match_kwargs)  #322 (line in Coconut source)




if TYPE_CHECKING:  #335 (line in Coconut source)
    @_coconut_tco  #335 (line in Coconut source)
    def _rendered_part(part: Part) -> State[T.Any, _Rendered]:  #335 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #335 (line in Coconut source)
            if _coconut.isinstance(part, Part):  #335 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = part[4]  #335 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, NestedParts) or _coconut.isinstance(_coconut_exhaustiveness_field_0, Content):  #335 (line in Coconut source)
                    pass  #335 (line in Coconut source)
                else:  #335 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #335 (line in Coconut source)
            else:  #335 (line in Coconut source)
                _coconut.match_must_be_total(part)  #335 (line in Coconut source)
        if _coconut.isinstance(part, Part) and _coconut.isinstance(part.partContent, NestedParts) and _coconut.bool():  #337 (line in Coconut source)
            _coconut_case_kind_0 = part.partType  #337 (line in Coconut source)
            _coconut_case_disposition_0 = part.partDisposition  #337 (line in Coconut source)
            _coconut_case_headers_0 = part.partHeaders  #337 (line in Coconut source)
            parts = part.partContent.parts  #337 (line in Coconut source)
            return (_all_rendered(_rendered_part, parts).__bind__(lambda nested: (  #338 (line in Coconut source)
                    _boundary.__fmap__(  #339 (line in Coconut source)
                        _coconut_partial(_multipart, _coconut_case_kind_0, (*_disposition_headers(_coconut_case_disposition_0), *_coconut_case_headers_0), nested)))))  #340 (line in Coconut source)
        if _coconut.isinstance(part, Part) and _coconut.isinstance(part.partContent, Content) and _coconut.bool():  #344 (line in Coconut source)
            _coconut_case_kind_1 = part.partType  #344 (line in Coconut source)
            encoding = part.partEncoding  #344 (line in Coconut source)
            _coconut_case_disposition_1 = part.partDisposition  #344 (line in Coconut source)
            _coconut_case_headers_1 = part.partHeaders  #344 (line in Coconut source)
            content = part.partContent.content  #344 (line in Coconut source)
            return State.__pure__(((  #344 (line in Coconut source)
                    (b"Content-Type", _coconut_case_kind_1),  #346 (line in Coconut source)
                    *_encoding_headers(encoding),  #347 (line in Coconut source)
                    *_disposition_headers(_coconut_case_disposition_1), *_coconut_case_headers_1),  #348 (line in Coconut source)
                _encoded(encoding, content)))  #351 (line in Coconut source)


        raise _coconut.NotImplementedError  #335 (line in Coconut source)
else:  #335 (line in Coconut source)
    @_coconut_tco  #335 (line in Coconut source)
    @_coconut_match_params('1 part', {"part": 'Part', "return": 'State[T.Any, _Rendered]'})  #335 (line in Coconut source)
    def _rendered_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #335 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #335 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #335 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #335 (line in Coconut source)
        if not _coconut_match_check_4:  #337 (line in Coconut source)
            if not TYPE_CHECKING:  #337 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Part)) if _coconut_match_args_len == 1 else False  #337 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #337 (line in Coconut source)
                if _coconut_match_args_len == 1:  #337 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #337 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, Part)):  #337 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Part and _coconut.len(_coconut_match_temp_26) == 5 else _coconut_match_data_fields(_coconut_match_temp_26, Part, 'Part', 5)  #337 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #337 (line in Coconut source)
                            _coconut_match_set_name_kind = _coconut_match_temp_27[0]  #337 (line in Coconut source)
                            _coconut_match_set_name_disposition = _coconut_match_temp_27[2]  #337 (line in Coconut source)
                            _coconut_match_set_name_headers = _coconut_match_temp_27[3]  #337 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_temp_27[4]  #337 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_28, NestedParts):  #337 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is NestedParts and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, NestedParts, 'NestedParts', 1)  #337 (line in Coconut source)
                                if _coconut_match_temp_29 is not None:  #337 (line in Coconut source)
                                    _coconut_match_set_name_parts = _coconut_match_temp_29[0]  #337 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #337 (line in Coconut source)
                                        _coconut_match_check_4 = True  #337 (line in Coconut source)
                if _coconut_match_check_4:  #337 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #337 (line in Coconut source)
                    disposition = _coconut_match_set_name_disposition  #337 (line in Coconut source)
                    headers = _coconut_match_set_name_headers  #337 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #337 (line in Coconut source)

                    return _coconut_tail_call_of(_all_rendered(_rendered_part, parts).__bind__)(lambda nested: (  #338 (line in Coconut source)
                            _boundary.__fmap__(  #339 (line in Coconut source)
                                _coconut_partial(_multipart, kind, (*_disposition_headers(disposition), *headers), nested))))  #340 (line in Coconut source)

        if not _coconut_match_check_4:  #344 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #344 (line in Coconut source)
                if _coconut_match_args_len == 1:  #344 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #344 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_30, Part)):  #344 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Part and _coconut.len(_coconut_match_temp_30) == 5 else _coconut_match_data_fields(_coconut_match_temp_30, Part, 'Part', 5)  #344 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #344 (line in Coconut source)
                            _coconut_match_set_name_kind = _coconut_match_temp_31[0]  #344 (line in Coconut source)
                            _coconut_match_set_name_encoding = _coconut_match_temp_31[1]  #344 (line in Coconut source)
                            _coconut_match_set_name_disposition = _coconut_match_temp_31[2]  #344 (line in Coconut source)
                            _coconut_match_set_name_headers = _coconut_match_temp_31[3]  #344 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_temp_31[4]  #344 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_32, Content):  #344 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is Content and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, Content, 'Content', 1)  #344 (line in Coconut source)
                                if _coconut_match_temp_33 is not None:  #344 (line in Coconut source)
                                    _coconut_match_set_name_content = _coconut_match_temp_33[0]  #344 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #344 (line in Coconut source)
                                        _coconut_match_check_4 = True  #344 (line in Coconut source)
                if _coconut_match_check_4:  #344 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #344 (line in Coconut source)
                    encoding = _coconut_match_set_name_encoding  #344 (line in Coconut source)
                    disposition = _coconut_match_set_name_disposition  #344 (line in Coconut source)
                    headers = _coconut_match_set_name_headers  #344 (line in Coconut source)
                    content = _coconut_match_set_name_content  #344 (line in Coconut source)

                    return _coconut_tail_call_of(State.__pure__)(((  #344 (line in Coconut source)
                            (b"Content-Type", kind),  #346 (line in Coconut source)
                            *_encoding_headers(encoding),  #347 (line in Coconut source)
                            *_disposition_headers(disposition),  #348 (line in Coconut source)
                            *headers),  #349 (line in Coconut source)
                        _encoded(encoding, content)))  #351 (line in Coconut source)



        if _coconut_match_check_4 is False:  #335 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rendered_part', _coconut_match_args, _coconut_match_kwargs)  #335 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #355 (line in Coconut source)

@_coconut_tco  #359 (line in Coconut source)
def _all_rendered(  #355 (line in Coconut source)
    render: _coconut.typing.Callable[[_coconut_typevar_A_0], State[T.Any, _Rendered]],  #356 (line in Coconut source)
    parts: _coconut.typing.Sequence[_coconut_typevar_A_0]  #357 (line in Coconut source)
    ) -> State[T.Any, _coconut.typing.Sequence[_Rendered]]:  #358 (line in Coconut source)
    if parts:  #359 (line in Coconut source)
        return _coconut_tail_call_of(mapM)(render, [*parts,])  #359 (line in Coconut source)
    return _coconut_tail_call_of(State.__pure__)(())  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_rendered)  #355 (line in Coconut source)


@do  #362 (line in Coconut source)
@_coconut_lazy_annotated  #363 (line in Coconut source)
async def _rendered(mail: Mail) -> State[T.Any, bytes]:  #363 (line in Coconut source)
    # (attachments were added last, but come at the end)
    parts = await _all_rendered(  #365 (line in Coconut source)
        lambda alternatives: _all_rendered(_rendered_part, alternatives).__bind__(  #366 (line in Coconut source)
            _coconut_partial(_joined, "multipart/alternative")),  #367 (line in Coconut source)
        mail.mailParts[::-1])  #369 (line in Coconut source)
    headers, body = await _joined("multipart/mixed", parts)  #371 (line in Coconut source)
    return State.__pure__(b"".join([  #372 (line in Coconut source)
        _addresses(b"From", [mail.mailFrom,]),  #373 (line in Coconut source)
        _addresses(b"To", mail.mailTo),  #374 (line in Coconut source)
        _addresses(b"Cc", mail.mailCc),  #375 (line in Coconut source)
        _addresses(b"Bcc", mail.mailBcc),  #376 (line in Coconut source)
        _render_headers([*mail.mailHeaders, (b"MIME-Version", "1.0"), *headers]),  #377 (line in Coconut source)
        b"\n",  #378 (line in Coconut source)
        body]))  #379 (line in Coconut source)



@_coconut_tco  #383 (line in Coconut source)
def renderMail(g: T.Any, mail: Mail) -> (_coconut.typing.Tuple[bytes, T.Any]):  #383 (line in Coconut source)
    """
    renderMail :: RandomGen g => g -> Mail -> (ByteString, g)
    -- with a generator for the boundaries between parts
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(runState)(_rendered(mail), g)  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderMail)  #383 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def renderMail_(mail: Mail) -> IO[bytes]:  #391 (line in Coconut source)
    """
    renderMail' :: Mail -> IO ByteString
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(getStdRandom)(lambda g: renderMail(g, mail))  #395 (line in Coconut source)


# Sending with a program:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderMail_)  #391 (line in Coconut source)


_SENDMAIL = "/usr/sbin/sendmail"  #400 (line in Coconut source)


if TYPE_CHECKING:  #403 (line in Coconut source)
    @_coconut_tco  #403 (line in Coconut source)
    def _check_sent(code: ExitCode) -> IO[Unit]:  #403 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ExitSuccess, 'ExitSuccess', 0)  # type: _coconut_matched_fields  #405 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ExitSuccess, _coconut.typing.cast(ExitSuccess, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #405 (line in Coconut source)
        if _coconut.is_instance(code, _coconut_case_instance_0):  #405 (line in Coconut source)
            return IO.__pure__(())  #405 (line in Coconut source)
        return throwIO(ErrorCall(f"sendmail exited with error code {code}"))  #406 (line in Coconut source)


else:  #403 (line in Coconut source)
    @_coconut_tco  #403 (line in Coconut source)
    @_coconut_match_params('0 code', {"code": 'ExitCode', "return": 'IO[Unit]'})  #403 (line in Coconut source)
    def _check_sent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #403 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #403 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #403 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #403 (line in Coconut source)
        if not _coconut_match_check_5:  #405 (line in Coconut source)
            if _coconut_match_args_len == 1:  #405 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #405 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, ExitSuccess if TYPE_CHECKING or _coconut_type(ExitSuccess) is _coconut_type else _coconut_checkable(ExitSuccess)):  #405 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, ExitSuccess, 'ExitSuccess', 0)  # type: _coconut_matched_fields  #405 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #405 (line in Coconut source)
                        if not _coconut_match_kwargs:  #405 (line in Coconut source)
                            _coconut_match_check_5 = True  #405 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #405 (line in Coconut source)
                        _coconut_match_check_5 = None  #405 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_34, ExitSuccess, 'ExitSuccess', 0, ())  #405 (line in Coconut source)
            if _coconut_match_check_5:  #405 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #405 (line in Coconut source)

        if not _coconut_match_check_5:  #406 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)):  #406 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #406 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_36  #406 (line in Coconut source)
                if not _coconut_match_kwargs:  #406 (line in Coconut source)
                    _coconut_match_check_5 = True  #406 (line in Coconut source)
            if _coconut_match_check_5:  #406 (line in Coconut source)
                code = _coconut_match_set_name_code  #406 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(ErrorCall(f"sendmail exited with error code {code}"))  #406 (line in Coconut source)



        if not _coconut_match_check_5:  #403 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _check_sent', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_0)  #403 (line in Coconut source)




@_coconut_tco  #409 (line in Coconut source)
def sendmailCustom(sm: str, opts: _coconut.typing.Sequence[str], message: bytes) -> IO[Unit]:  #409 (line in Coconut source)
    """
    sendmailCustom :: FilePath -> [String] -> ByteString -> IO ()
    -- with the path of the program, and its options
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of((bind))(  #414 (line in Coconut source)
        runProcess(setStdin(byteStringInput(message), proc(sm, opts))),  #415 (line in Coconut source)
        _check_sent)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendmailCustom)  #409 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def sendmailCustomCaptureOutput(  #420 (line in Coconut source)
    sm: str,  #421 (line in Coconut source)
    opts: _coconut.typing.Sequence[str],  #422 (line in Coconut source)
    message: bytes  #423 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[bytes, bytes])]:  #424 (line in Coconut source)
    """
    sendmailCustomCaptureOutput :: FilePath -> [String] -> ByteString -> IO (ByteString, ByteString)
    -- gives its output and what it said on stderr
    """  #428 (line in Coconut source)
    @_coconut_tco  #429 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #429 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #429 (line in Coconut source)
        if TYPE_CHECKING:  #429 (line in Coconut source)
            _coconut_match_set_name_code = _coconut.unmatched  #429 (line in Coconut source)
            _coconut_match_set_name_out = _coconut.unmatched  #429 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #429 (line in Coconut source)
            code = _coconut.unmatched  #430 (line in Coconut source)
            out = _coconut.unmatched  #430 (line in Coconut source)
            err = _coconut.unmatched  #430 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #429 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #429 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #429 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #429 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_match_args[0]  #429 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_37) == 3)):  #429 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #429 (line in Coconut source)
        _coconut_match_set_name_code = _coconut_match_temp_37[0]  #429 (line in Coconut source)
        _coconut_match_set_name_out = _coconut_match_temp_37[1]  #429 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_match_temp_37[2]  #429 (line in Coconut source)
        if _coconut_match_kwargs:  #429 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #429 (line in Coconut source)
        code = _coconut_match_set_name_code  #429 (line in Coconut source)
        out = _coconut_match_set_name_out  #429 (line in Coconut source)
        err = _coconut_match_set_name_err  #429 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #429 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((code, out, err))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #429 (line in Coconut source)
        return _coconut_tail_call_of(_check_sent(code).__fmap__)(lambda _: (out, err))  #430 (line in Coconut source)

    return _coconut_tail_call_of((bind))(readProcess(setStdin(byteStringInput(message), proc(sm, opts))), (_coconut_lambda_0))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendmailCustomCaptureOutput)  #420 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def sendmail(message: bytes) -> IO[Unit]:  #434 (line in Coconut source)
    """
    sendmail :: ByteString -> IO ()
    -- with the system's sendmail, which finds in the message who it's for
    """  #438 (line in Coconut source)
    return _coconut_tail_call_of(sendmailCustom)(_SENDMAIL, ["-t",], message)  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendmail)  #434 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def renderSendMail(mail: Mail) -> IO[Unit]:  #442 (line in Coconut source)
    """
    renderSendMail :: Mail -> IO ()
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of((bind))(renderMail_(mail), sendmail)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSendMail)  #442 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def renderSendMailCustom(sm: str, opts: _coconut.typing.Sequence[str], mail: Mail) -> IO[Unit]:  #449 (line in Coconut source)
    """
    renderSendMailCustom :: FilePath -> [String] -> Mail -> IO ()
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of((bind))(renderMail_(mail), _coconut_partial(sendmailCustom, sm, opts))  #453 (line in Coconut source)


# Making mails:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSendMailCustom)  #449 (line in Coconut source)


def emptyMail(sender: Address) -> Mail:  #459 (line in Coconut source)
    """
    emptyMail :: Address -> Mail
    """  #462 (line in Coconut source)
    return Mail(sender)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptyMail)  #459 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def addPart(alternatives: Alternatives, mail: Mail) -> Mail:  #466 (line in Coconut source)
    """
    addPart :: Alternatives -> Mail -> Mail
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of(mail._replace)(mailParts=(alternatives, *mail.mailParts))  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPart)  #466 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def plainPart(body: str) -> Part:  #473 (line in Coconut source)
    """
    plainPart :: Text -> Part
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(_text_part)("text/plain; charset=utf-8", body)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plainPart)  #473 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def htmlPart(body: str) -> Part:  #480 (line in Coconut source)
    """
    htmlPart :: Text -> Part
    """  #483 (line in Coconut source)
    return _coconut_tail_call_of(_text_part)("text/html; charset=utf-8", body)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlPart)  #480 (line in Coconut source)


def _text_part(kind: str, body: str) -> Part:  #487 (line in Coconut source)
    return Part(kind, QuotedPrintableText(), DefaultDisposition(), (), Content(body.encode()))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_part)  #487 (line in Coconut source)


def relatedPart(parts: _coconut.typing.Sequence[Part]) -> Part:  #491 (line in Coconut source)
    """
    relatedPart :: [Part] -> Part
    -- some HTML, and the images in it
    """  #495 (line in Coconut source)
    return Part(  #496 (line in Coconut source)
        "multipart/related", NoEncoding(), DefaultDisposition(), (), NestedParts(parts))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relatedPart)  #491 (line in Coconut source)


def filePartBS(contentType: str, name: str, content: bytes) -> Part:  #501 (line in Coconut source)
    """
    filePartBS :: Text -> Text -> ByteString -> Part
    """  #504 (line in Coconut source)
    return Part(contentType, Base64(), AttachmentDisposition(name), (), Content(content))  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filePartBS)  #501 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def filePart(contentType: str, path: str) -> IO[Part]:  #508 (line in Coconut source)
    """
    filePart :: Text -> FilePath -> IO Part
    """  #511 (line in Coconut source)
    return _coconut_tail_call_of(readFile(path).__fmap__)(_coconut_partial(filePartBS, contentType, takeFileName(path)))  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filePart)  #508 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def addAttachment(contentType: str, path: str, mail: Mail) -> IO[Mail]:  #515 (line in Coconut source)
    """
    addAttachment :: Text -> FilePath -> Mail -> IO Mail
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(filePart(contentType, path).__fmap__)(lambda part: addPart([part,], mail))  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addAttachment)  #515 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def addAttachments(files: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], mail: Mail) -> IO[Mail]:  #522 (line in Coconut source)
    """
    addAttachments :: [(Text, FilePath)] -> Mail -> IO Mail
    -- given the type and path of each
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO.__pure__(mail),  #527 (line in Coconut source)
        (lambda start: foldM(  #528 (line in Coconut source)
            lambda found, file: addAttachment(file[0], file[1], found), start, files)))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addAttachments)  #522 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def addAttachmentBS(contentType: str, name: str, content: bytes, mail: Mail) -> Mail:  #534 (line in Coconut source)
    """
    addAttachmentBS :: Text -> Text -> ByteString -> Mail -> Mail
    """  #537 (line in Coconut source)
    return _coconut_tail_call_of(addPart)([filePartBS(contentType, name, content),], mail)  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addAttachmentBS)  #534 (line in Coconut source)


def addAttachmentsBS(files: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str, bytes])], mail: Mail) -> Mail:  #541 (line in Coconut source)
    """
    addAttachmentsBS :: [(Text, Text, ByteString)] -> Mail -> Mail
    -- given the type, name, and content of each
    """  #545 (line in Coconut source)
    return reduce(  #546 (line in Coconut source)
        lambda found, file: addAttachmentBS(file[0], file[1], file[2], found),  #547 (line in Coconut source)
        files,  #548 (line in Coconut source)
        mail)  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addAttachmentsBS)  #541 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def addImage(image: InlineImage) -> IO[Part]:  #553 (line in Coconut source)
    """
    addImage :: InlineImage -> IO Part
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(_image_content(image.imageContent).__fmap__)(lambda content: Part(  #557 (line in Coconut source)
        image.imageContentType,  #558 (line in Coconut source)
        Base64(),  #559 (line in Coconut source)
        InlineDisposition(image.imageCID), (),  #560 (line in Coconut source)
        Content(content)))  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addImage)  #553 (line in Coconut source)


if TYPE_CHECKING:  #566 (line in Coconut source)
    @_coconut_tco  #566 (line in Coconut source)
    def _image_content(content: ImageContent) -> IO[bytes]:  #566 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #566 (line in Coconut source)
            if _coconut.isinstance(content, ImageFilePath) or _coconut.isinstance(content, ImageByteString):  #566 (line in Coconut source)
                pass  #566 (line in Coconut source)
            else:  #566 (line in Coconut source)
                _coconut.match_must_be_total(content)  #566 (line in Coconut source)
        if _coconut.isinstance(content, ImageFilePath):  #568 (line in Coconut source)
            path = content.path  #568 (line in Coconut source)
            return readFile(path)  #568 (line in Coconut source)
        if _coconut.isinstance(content, ImageByteString):  #569 (line in Coconut source)
            _coconut_case_content_0 = content.content  #569 (line in Coconut source)
            return IO.__pure__(_coconut_case_content_0)  #569 (line in Coconut source)


        raise _coconut.NotImplementedError  #566 (line in Coconut source)
else:  #566 (line in Coconut source)
    @_coconut_tco  #566 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'ImageContent', "return": 'IO[bytes]'})  #566 (line in Coconut source)
    def _image_content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #566 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #566 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #566 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #566 (line in Coconut source)
        if not _coconut_match_check_6:  #568 (line in Coconut source)
            if _coconut_match_args_len == 1:  #568 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #568 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, ImageFilePath):  #568 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is ImageFilePath and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, ImageFilePath, 'ImageFilePath', 1)  #568 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #568 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_39[0]  #568 (line in Coconut source)
                        if not _coconut_match_kwargs:  #568 (line in Coconut source)
                            _coconut_match_check_6 = True  #568 (line in Coconut source)
            if _coconut_match_check_6:  #568 (line in Coconut source)
                path = _coconut_match_set_name_path  #568 (line in Coconut source)

                return _coconut_tail_call_of(readFile)(path)  #568 (line in Coconut source)

        if not _coconut_match_check_6:  #569 (line in Coconut source)
            if _coconut_match_args_len == 1:  #569 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #569 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, ImageByteString):  #569 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is ImageByteString and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, ImageByteString, 'ImageByteString', 1)  #569 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #569 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_41[0]  #569 (line in Coconut source)
                        if not _coconut_match_kwargs:  #569 (line in Coconut source)
                            _coconut_match_check_6 = True  #569 (line in Coconut source)
            if _coconut_match_check_6:  #569 (line in Coconut source)
                content = _coconut_match_set_name_content  #569 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(content)  #569 (line in Coconut source)



        if _coconut_match_check_6 is False:  #566 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _image_content', _coconut_match_args, _coconut_match_kwargs)  #566 (line in Coconut source)




@_coconut_tco  #572 (line in Coconut source)
def mkImageParts(images: _coconut.typing.Sequence[InlineImage]) -> IO[_coconut.typing.Sequence[Part]]:  #572 (line in Coconut source)
    """
    mkImageParts :: [InlineImage] -> IO [Part]
    """  #575 (line in Coconut source)
    if images:  #576 (line in Coconut source)
        return _coconut_tail_call_of(mapM)(addImage, [*images,])  #576 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkImageParts)  #572 (line in Coconut source)


def _from_to_subject(sender: Address, to: _coconut.typing.Sequence[Address], subject: str) -> Mail:  #579 (line in Coconut source)
    return Mail(sender, to, mailHeaders=((b"Subject", subject),))  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_to_subject)  #579 (line in Coconut source)


@_coconut_tco  #583 (line in Coconut source)
def simpleMail(  #583 (line in Coconut source)
    to: Address,  #584 (line in Coconut source)
    sender: Address,  #585 (line in Coconut source)
    subject: str,  #586 (line in Coconut source)
    plainBody: str,  #587 (line in Coconut source)
    htmlBody: str,  #588 (line in Coconut source)
    attachments: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #589 (line in Coconut source)
    ) -> IO[Mail]:  #590 (line in Coconut source)
    """
    simpleMail :: Address -> Address -> Text -> Text -> Text -> [(Text, FilePath)] -> IO Mail
    -- the type and path of each attachment are last
    """  #594 (line in Coconut source)
    return _coconut_tail_call_of((addAttachments))(attachments,  #595 (line in Coconut source)
        (addPart)([plainPart(plainBody), htmlPart(htmlBody)],  #597 (line in Coconut source)
        _from_to_subject(sender, [to,], subject)))  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleMail)  #583 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def simpleMail_(to: Address, sender: Address, subject: str, body: str) -> Mail:  #602 (line in Coconut source)
    """
    simpleMail' :: Address -> Address -> Text -> Text -> Mail
    -- only plain text
    """  #606 (line in Coconut source)
    return _coconut_tail_call_of(addPart)([plainPart(body),], _from_to_subject(sender, [to,], subject))  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleMail_)  #602 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def simpleMailInMemory(  #610 (line in Coconut source)
    to: Address,  #611 (line in Coconut source)
    sender: Address,  #612 (line in Coconut source)
    subject: str,  #613 (line in Coconut source)
    plainBody: str,  #614 (line in Coconut source)
    htmlBody: str,  #615 (line in Coconut source)
    attachments: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str, bytes])]  #616 (line in Coconut source)
    ) -> Mail:  #617 (line in Coconut source)
    """
    simpleMailInMemory :: Address -> Address -> Text -> Text -> Text -> [(Text, Text, ByteString)] -> Mail
    -- the type, name, and content of each attachment are last
    """  #621 (line in Coconut source)
    return _coconut_tail_call_of((addAttachmentsBS))(attachments,  #622 (line in Coconut source)
        (addPart)([plainPart(plainBody), htmlPart(htmlBody)],  #624 (line in Coconut source)
        _from_to_subject(sender, [to,], subject)))  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleMailInMemory)  #610 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def simpleMailWithImages(  #629 (line in Coconut source)
    to: _coconut.typing.Sequence[Address],  #630 (line in Coconut source)
    sender: Address,  #631 (line in Coconut source)
    subject: str,  #632 (line in Coconut source)
    plainBody: str,  #633 (line in Coconut source)
    htmlBody: str,  #634 (line in Coconut source)
    images: _coconut.typing.Sequence[InlineImage],  #635 (line in Coconut source)
    attachments: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #636 (line in Coconut source)
    ) -> IO[Mail]:  #637 (line in Coconut source)
    """
    simpleMailWithImages :: [Address] -> Address -> Text -> Text -> Text -> [InlineImage] -> [(Text, FilePath)] -> IO Mail
    -- the HTML has an image as <img src="cid:NAME">, with its imageCID
    """  #641 (line in Coconut source)
    return _coconut_tail_call_of(mkImageParts(images).__bind__)(lambda parts:  #642 (line in Coconut source)
        ((addAttachments)(attachments,  #645 (line in Coconut source)
        (addPart)([plainPart(plainBody), relatedPart([htmlPart(htmlBody), *parts])],  #644 (line in Coconut source)
        _from_to_subject(sender, to, subject)))))  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleMailWithImages)  #629 (line in Coconut source)


__all__ = [  #649 (line in Coconut source)
    "Boundary",  #650 (line in Coconut source)
    "Mail",  #651 (line in Coconut source)
    "emptyMail",  #652 (line in Coconut source)
    "Address",  #653 (line in Coconut source)
    "fromString",  #654 (line in Coconut source)
    "Alternatives",  #655 (line in Coconut source)
    "Part",  #656 (line in Coconut source)
    "PartContent",  #657 (line in Coconut source)
    "Content",  #658 (line in Coconut source)
    "NestedParts",  #659 (line in Coconut source)
    "Disposition",  #660 (line in Coconut source)
    "AttachmentDisposition",  #661 (line in Coconut source)
    "InlineDisposition",  #662 (line in Coconut source)
    "DefaultDisposition",  #663 (line in Coconut source)
    "Encoding",  #664 (line in Coconut source)
    "NoEncoding",  #665 (line in Coconut source)
    "Base64",  #666 (line in Coconut source)
    "QuotedPrintableText",  #667 (line in Coconut source)
    "QuotedPrintableBinary",  #668 (line in Coconut source)
    "InlineImage",  #669 (line in Coconut source)
    "ImageContent",  #670 (line in Coconut source)
    "ImageFilePath",  #671 (line in Coconut source)
    "ImageByteString",  #672 (line in Coconut source)
    "Headers",  #673 (line in Coconut source)
    "renderMail",  #674 (line in Coconut source)
    "renderMail_",  #675 (line in Coconut source)
    "sendmail",  #676 (line in Coconut source)
    "sendmailCustom",  #677 (line in Coconut source)
    "sendmailCustomCaptureOutput",  #678 (line in Coconut source)
    "renderSendMail",  #679 (line in Coconut source)
    "renderSendMailCustom",  #680 (line in Coconut source)
    "simpleMail",  #681 (line in Coconut source)
    "simpleMail_",  #682 (line in Coconut source)
    "simpleMailInMemory",  #683 (line in Coconut source)
    "simpleMailWithImages",  #684 (line in Coconut source)
    "addPart",  #685 (line in Coconut source)
    "addAttachment",  #686 (line in Coconut source)
    "addAttachments",  #687 (line in Coconut source)
    "addAttachmentBS",  #688 (line in Coconut source)
    "addAttachmentsBS",  #689 (line in Coconut source)
    "renderAddress",  #690 (line in Coconut source)
    "htmlPart",  #691 (line in Coconut source)
    "plainPart",  #692 (line in Coconut source)
    "filePart",  #693 (line in Coconut source)
    "filePartBS",  #694 (line in Coconut source)
    "randomString",  #695 (line in Coconut source)
    "quotedPrintable",  #696 (line in Coconut source)
    "relatedPart",  #697 (line in Coconut source)
    "addImage",  #698 (line in Coconut source)
    "mkImageParts"]  #699 (line in Coconut source)
