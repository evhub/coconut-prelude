#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdd018ca9

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/WaiAppStatic/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
WaiAppStatic.Types (the wai-app-static package): files and folders, wherever
they're from, and the settings of an application that serves them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import os as _os  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.foldable import mapM  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #13 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #14 (line in Coconut source)
from prelude.Network.Mime import MimeType  #15 (line in Coconut source)
from prelude.Network.Wai import Application  #16 (line in Coconut source)
from prelude.Network.Wai import Response  #16 (line in Coconut source)


@deriving(Ord)  #19 (line in Coconut source)
class Piece(_coconut.NamedTuple("Piece", [("name", 'str')])):  #20 (line in Coconut source)
    """
    newtype Piece
    -- a part of a path, which toPiece makes sure is safe
    """  #24 (line in Coconut source)


    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('name',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        name: str  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #20 (line in Coconut source)

def fromPiece(piece: Piece) -> str:  #27 (line in Coconut source)
    """
    fromPiece :: Piece -> Text
    """  #30 (line in Coconut source)
    return piece.name  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPiece)  #27 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def toPiece(name: str) -> Maybe[Piece]:  #34 (line in Coconut source)
        """
    toPiece :: Text -> Maybe Piece
    -- Nothing for what starts with a period, or has a slash in it, either of
    --  which could be a way out of the folder that's served (or to something
    --  hidden in it)
    """  #34 (line in Coconut source)

        if name.startswith(".") or not _BAD.isdisjoint(name):  #42 (line in Coconut source)
            return nothing  #42 (line in Coconut source)
        return Just(Piece(name))  #43 (line in Coconut source)


# (a backslash or a colon can be a way out on Windows, and no file can have a null in its name)
else:  #34 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'str', "return": 'Maybe[Piece]'})  #34 (line in Coconut source)
    def toPiece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)
        """
    toPiece :: Text -> Maybe Piece
    -- Nothing for what starts with a period, or has a slash in it, either of
    --  which could be a way out of the folder that's served (or to something
    --  hidden in it)
    """  #34 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #42 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_0  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                name = _coconut_match_set_name_name  #42 (line in Coconut source)
                if name.startswith(".") or not _BAD.isdisjoint(name):  #42 (line in Coconut source)

                    return nothing  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut_match_check_0 = False  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #43 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_1  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                name = _coconut_match_set_name_name  #43 (line in Coconut source)

                return _coconut_tail_call_of(Just)(Piece(name))  #43 (line in Coconut source)




        if _coconut_match_check_0 is False:  #34 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toPiece', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)




_BAD = frozenset("/\0" if _os.name != "nt" else "/\0\\:")  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def unsafeToPiece(name: str) -> Piece:  #50 (line in Coconut source)
    """
    unsafeToPiece :: Text -> Piece
    -- without checking it
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(Piece)(name)  #55 (line in Coconut source)


#: type Pieces = [Piece]
#: -- the path of a request; the folder that's served is []
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeToPiece)  #50 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    Pieces = _coconut.TypeAliasType("Pieces", '_coconut.typing.Sequence[Piece]')  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    Pieces = _coconut_type_alias('Pieces', '_coconut.typing.Sequence[Piece]', _coconut.globals())  #60 (line in Coconut source)



@_coconut_tco  #63 (line in Coconut source)
def toPieces(names: _coconut.typing.Sequence[str]) -> Maybe[Pieces]:  #63 (line in Coconut source)
    """
    toPieces :: [Text] -> Maybe Pieces
    """  #66 (line in Coconut source)
    if not names:  #67 (line in Coconut source)
        return _coconut_tail_call_of(Just)([])  #67 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(toPiece, names)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPieces)  #63 (line in Coconut source)


class _coconut_union_MaxAge(_coconut.union_base):  #70 (line in Coconut source)
    """
    data MaxAge = NoMaxAge | MaxAgeSeconds Int | MaxAgeForever | NoStore | NoCache
    -- for how long a browser can use a file without asking for it again.
    --  MaxAgeForever is a year, NoStore never keeps it, and NoCache always asks
    --  whether it's changed.
    """  #76 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoMaxAge], _coconut.typing.Type[MaxAgeSeconds], _coconut.typing.Type[MaxAgeForever], _coconut.typing.Type[NoStore], _coconut.typing.Type[NoCache]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MaxAge]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('NoMaxAge', 'MaxAgeSeconds', 'MaxAgeForever', 'NoStore', 'NoCache')  #70 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_MaxAge = _coconut.class_named(_coconut_py_str('MaxAge'))(_coconut_union_MaxAge)  #70 (line in Coconut source)
class NoMaxAge(_coconut_union_MaxAge, _coconut.collections.namedtuple("NoMaxAge", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

class MaxAgeSeconds(_coconut_union_MaxAge, _coconut.NamedTuple("MaxAgeSeconds", [("seconds", 'int')]), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('seconds',)  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        seconds: int  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seconds,) = _coconut.data_field_getters(1)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seconds',))  #78 (line in Coconut source)
class MaxAgeForever(_coconut_union_MaxAge, _coconut.collections.namedtuple("MaxAgeForever", ()), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ()  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)

class NoStore(_coconut_union_MaxAge, _coconut.collections.namedtuple("NoStore", ()), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ()  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

class NoCache(_coconut_union_MaxAge, _coconut.collections.namedtuple("NoCache", ()), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ()  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)



#: type FolderName = Piece
if TYPE_CHECKING:  #70 (line in Coconut source)
    MaxAge = NoMaxAge | MaxAgeSeconds | MaxAgeForever | NoStore | NoCache  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_MaxAge.__union_variants__ = (NoMaxAge, MaxAgeSeconds, MaxAgeForever, NoStore, NoCache)  #70 (line in Coconut source)
    _coconut_union_MaxAge.__union__ = _coconut_union_MaxAge  #70 (line in Coconut source)
    MaxAge = _coconut_union_MaxAge  #70 (line in Coconut source)

if TYPE_CHECKING:  #85 (line in Coconut source)
    FolderName = _coconut.TypeAliasType("FolderName", 'Piece')  # type: _coconut.typing.TypeAlias  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    FolderName = _coconut_type_alias('FolderName', 'Piece', _coconut.globals())  #85 (line in Coconut source)



class File(_coconut.NamedTuple("File", [("fileGetSize", 'int'), ("fileToResponse", '_coconut.typing.Callable[[Status, ResponseHeaders], Response]'), ("fileName", 'Piece'), ("fileGetHash", 'IO[Maybe[bytes]]'), ("fileGetModified", 'Maybe[int]')])):  #88 (line in Coconut source)
    """
    data File = File {fileGetSize :: Integer, fileToResponse :: Status -> ResponseHeaders -> Response, fileName :: Piece, fileGetHash :: IO (Maybe ByteString), fileGetModified :: Maybe EpochTime}
    """  #97 (line in Coconut source)


    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('fileGetSize', 'fileToResponse', 'fileName', 'fileGetHash', 'fileGetModified')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        fileGetSize: int  #88 (line in Coconut source)
        fileToResponse: _coconut.typing.Callable[[Status, ResponseHeaders], Response]  #88 (line in Coconut source)
        fileName: Piece  #88 (line in Coconut source)
        fileGetHash: IO[Maybe[bytes]]  #88 (line in Coconut source)
        fileGetModified: Maybe[int]  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fileGetSize, fileToResponse, fileName, fileGetHash, fileGetModified,) = _coconut.data_field_getters(5)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fileGetSize', 'fileToResponse', 'fileName', 'fileGetHash', 'fileGetModified'))  #88 (line in Coconut source)

class Folder(_coconut.NamedTuple("Folder", [("folderContents", '_coconut.typing.Sequence[Either[FolderName, File]]')])):  #100 (line in Coconut source)
    """
    data Folder = Folder {folderContents :: [Either FolderName File]}
    """  #103 (line in Coconut source)


    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('folderContents',)  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        folderContents: _coconut.typing.Sequence[Either[FolderName, File]]  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (folderContents,) = _coconut.data_field_getters(1)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('folderContents',))  #100 (line in Coconut source)

class _coconut_union_LookupResult(_coconut.union_base):  #106 (line in Coconut source)
    """
    data LookupResult = LRFile File | LRFolder Folder | LRNotFound
    """  #109 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LRFile], _coconut.typing.Type[LRFolder], _coconut.typing.Type[LRNotFound]], ...]]'  #106 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LookupResult]]'  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        _coconut_union_variants = ('LRFile', 'LRFolder', 'LRNotFound')  #106 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_LookupResult = _coconut.class_named(_coconut_py_str('LookupResult'))(_coconut_union_LookupResult)  #106 (line in Coconut source)
class LRFile(_coconut_union_LookupResult, _coconut.NamedTuple("LRFile", [("file", 'File')]), _coconut.union_variant):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('file',)  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        file: File  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (file,) = _coconut.data_field_getters(1)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('file',))  #110 (line in Coconut source)
class LRFolder(_coconut_union_LookupResult, _coconut.NamedTuple("LRFolder", [("folder", 'Folder')]), _coconut.union_variant):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('folder',)  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        folder: Folder  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (folder,) = _coconut.data_field_getters(1)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('folder',))  #111 (line in Coconut source)
class LRNotFound(_coconut_union_LookupResult, _coconut.collections.namedtuple("LRNotFound", ()), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ()  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)



#: type Listing = Pieces -> Folder -> IO Builder
#: -- the page for a folder, in HTML; its bytes, or a Builder of them
if TYPE_CHECKING:  #106 (line in Coconut source)
    LookupResult = LRFile | LRFolder | LRNotFound  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    _coconut_union_LookupResult.__union_variants__ = (LRFile, LRFolder, LRNotFound)  #106 (line in Coconut source)
    _coconut_union_LookupResult.__union__ = _coconut_union_LookupResult  #106 (line in Coconut source)
    LookupResult = _coconut_union_LookupResult  #106 (line in Coconut source)

if TYPE_CHECKING:  #117 (line in Coconut source)
    Listing = _coconut.TypeAliasType("Listing", '_coconut.typing.Callable[[Pieces, Folder], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    Listing = _coconut_type_alias('Listing', '_coconut.typing.Callable[[Pieces, Folder], IO[T.Any]]', _coconut.globals())  #117 (line in Coconut source)



class StaticSettings(_coconut.NamedTuple("StaticSettings", [("ssLookupFile", '_coconut.typing.Callable[[Pieces], IO[LookupResult]]'), ("ssGetMimeType", '_coconut.typing.Callable[[File], IO[MimeType]]'), ("ssIndices", 'Pieces'), ("ssListing", 'Maybe[Listing]'), ("ssMaxAge", 'MaxAge'), ("ssMkRedirect", '_coconut.typing.Callable[[Pieces, bytes], bytes]'), ("ssRedirectToIndex", 'bool'), ("ssUseHash", 'bool'), ("ssAddTrailingSlash", 'bool'), ("ss404Handler", 'Maybe[Application]')])):  #120 (line in Coconut source)
    """
    data StaticSettings
    -- change some with ._replace(...):
    --  * ssLookupFile: finds a file or a folder
    --  * ssGetMimeType: a file's type
    --  * ssIndices: the names of files to give for the folders they're in,
    --    the first that there is
    --  * ssListing: a page of what's in a folder, if it has none of those
    --  * ssMaxAge: how long browsers can keep things
    --  * ssMkRedirect: from the path that was asked for, and another, a URL
    --  * ssRedirectToIndex: whether to redirect from a folder to its index,
    --    rather than give it
    --  * ssUseHash: whether browsers ask if a file's changed by its contents
    --    (an ETag) rather than when it was modified
    --  * ssAddTrailingSlash: whether folders' paths have to end with a slash,
    --    which makes links in their index.html work
    --  * ss404Handler: what answers when there's nothing there
    """  #149 (line in Coconut source)


    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('ssLookupFile', 'ssGetMimeType', 'ssIndices', 'ssListing', 'ssMaxAge', 'ssMkRedirect', 'ssRedirectToIndex', 'ssUseHash', 'ssAddTrailingSlash', 'ss404Handler')  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        ssLookupFile: _coconut.typing.Callable[[Pieces], IO[LookupResult]]  #120 (line in Coconut source)
        ssGetMimeType: _coconut.typing.Callable[[File], IO[MimeType]]  #120 (line in Coconut source)
        ssIndices: Pieces  #120 (line in Coconut source)
        ssListing: Maybe[Listing]  #120 (line in Coconut source)
        ssMaxAge: MaxAge  #120 (line in Coconut source)
        ssMkRedirect: _coconut.typing.Callable[[Pieces, bytes], bytes]  #120 (line in Coconut source)
        ssRedirectToIndex: bool  #120 (line in Coconut source)
        ssUseHash: bool  #120 (line in Coconut source)
        ssAddTrailingSlash: bool  #120 (line in Coconut source)
        ss404Handler: Maybe[Application]  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ssLookupFile, ssGetMimeType, ssIndices, ssListing, ssMaxAge, ssMkRedirect, ssRedirectToIndex, ssUseHash, ssAddTrailingSlash, ss404Handler,) = _coconut.data_field_getters(10)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    def __new__(cls,  #120 (line in Coconut source)
        ssLookupFile: _coconut.typing.Callable[[Pieces], IO[LookupResult]],  #121 (line in Coconut source)
        ssGetMimeType: _coconut.typing.Callable[[File], IO[MimeType]],  #122 (line in Coconut source)
        ssIndices: Pieces,  #123 (line in Coconut source)
        ssListing: Maybe[Listing],  #124 (line in Coconut source)
        ssMaxAge: MaxAge,  #125 (line in Coconut source)
        ssMkRedirect: _coconut.typing.Callable[[Pieces, bytes], bytes],  #126 (line in Coconut source)
        ssRedirectToIndex: bool=False,  #127 (line in Coconut source)
        ssUseHash: bool=False,  #128 (line in Coconut source)
        ssAddTrailingSlash: bool=False,  #129 (line in Coconut source)
        ss404Handler: Maybe[Application]=nothing):  #130 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ssLookupFile, ssGetMimeType, ssIndices, ssListing, ssMaxAge, ssMkRedirect, ssRedirectToIndex, ssUseHash, ssAddTrailingSlash, ss404Handler))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        _coconut_data_defaults = {6: __new__.__defaults__[0], 7: __new__.__defaults__[1], 8: __new__.__defaults__[2], 9: __new__.__defaults__[3]}  #120 (line in Coconut source)
        _field_defaults = {"ssRedirectToIndex": __new__.__defaults__[0], "ssUseHash": __new__.__defaults__[1], "ssAddTrailingSlash": __new__.__defaults__[2], "ss404Handler": __new__.__defaults__[3]}  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ssLookupFile', 'ssGetMimeType', 'ssIndices', 'ssListing', 'ssMaxAge', 'ssMkRedirect', 'ssRedirectToIndex', 'ssUseHash', 'ssAddTrailingSlash', 'ss404Handler'))  #120 (line in Coconut source)

__all__ = [  #152 (line in Coconut source)
    "Piece",  #153 (line in Coconut source)
    "toPiece",  #154 (line in Coconut source)
    "fromPiece",  #155 (line in Coconut source)
    "unsafeToPiece",  #156 (line in Coconut source)
    "Pieces",  #157 (line in Coconut source)
    "toPieces",  #158 (line in Coconut source)
    "MaxAge",  #159 (line in Coconut source)
    "NoMaxAge",  #160 (line in Coconut source)
    "MaxAgeSeconds",  #161 (line in Coconut source)
    "MaxAgeForever",  #162 (line in Coconut source)
    "NoStore",  #163 (line in Coconut source)
    "NoCache",  #164 (line in Coconut source)
    "FolderName",  #165 (line in Coconut source)
    "Folder",  #166 (line in Coconut source)
    "File",  #167 (line in Coconut source)
    "LookupResult",  #168 (line in Coconut source)
    "LRFile",  #169 (line in Coconut source)
    "LRFolder",  #170 (line in Coconut source)
    "LRNotFound",  #171 (line in Coconut source)
    "Listing",  #172 (line in Coconut source)
    "StaticSettings"]  #173 (line in Coconut source)
