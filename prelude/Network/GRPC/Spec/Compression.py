#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb504fdbd

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/GRPC/Spec/Compression.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Spec.Compression (the grpc-spec package): ways to make messages
shorter.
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



from prelude.base.types import error  #6 (line in Coconut source)
import prelude.Codec.Compression.GZip as _GZip  #7 (line in Coconut source)
import prelude.Codec.Compression.Zlib as _Zlib  #8 (line in Coconut source)


#: data CompressionId = Identity | GZip | Deflate | Snappy | Custom String
#: -- (here, the name itself, such as "gzip")
if TYPE_CHECKING:  #13 (line in Coconut source)
    CompressionId = _coconut.TypeAliasType("CompressionId", 'str')  # type: _coconut.typing.TypeAlias  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    CompressionId = _coconut_type_alias('CompressionId', 'str', _coconut.globals())  #13 (line in Coconut source)



class Compression(_coconut.NamedTuple("Compression", [("compressionId", 'CompressionId'), ("compress", '_coconut.typing.Callable[[bytes], bytes]'), ("decompress", '_coconut.typing.Callable[[bytes], bytes]'), ("uncompressedSizeThreshold", '_coconut.typing.Callable[[int], bool]')])):  #16 (line in Coconut source)
    """
    data Compression = Compression {
        compressionId :: CompressionId,
        compress :: ByteString -> ByteString,
        decompress :: ByteString -> ByteString,
        uncompressedSizeThreshold :: Int64 -> Bool
            -- whether it's worth it, for a message of that length
    }
    """  #30 (line in Coconut source)

    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('compressionId', 'compress', 'decompress', 'uncompressedSizeThreshold')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        compressionId: CompressionId  #16 (line in Coconut source)
        compress: _coconut.typing.Callable[[bytes], bytes]  #16 (line in Coconut source)
        decompress: _coconut.typing.Callable[[bytes], bytes]  #16 (line in Coconut source)
        uncompressedSizeThreshold: _coconut.typing.Callable[[int], bool]  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (compressionId, compress, decompress, uncompressedSizeThreshold,) = _coconut.data_field_getters(4)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    def __new__(cls,  #16 (line in Coconut source)
        compressionId: CompressionId,  #17 (line in Coconut source)
        compress: _coconut.typing.Callable[[bytes], bytes],  #18 (line in Coconut source)
        decompress: _coconut.typing.Callable[[bytes], bytes],  #19 (line in Coconut source)
        uncompressedSizeThreshold: _coconut.typing.Callable[[int], bool]=lambda _: True):  #20 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (compressionId, compress, decompress, uncompressedSizeThreshold))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #16 (line in Coconut source)
        _field_defaults = {"uncompressedSizeThreshold": __new__.__defaults__[0]}  #16 (line in Coconut source)

    def __showsPrec__(self, _d: int) -> _coconut.typing.Callable[[str], str]:  #32 (line in Coconut source)
        return (_coconut_left_section(_coconut.operator.add, f"<Compression {self.compressionId}>"))  #33 (line in Coconut source)


    #: noCompression :: Compression

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('compressionId', 'compress', 'decompress', 'uncompressedSizeThreshold'))  #32 (line in Coconut source)

noCompression: Compression = Compression("identity", ident, ident, lambda _: False)  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)

#: gzip :: Compression
gzip: Compression = Compression("gzip", _GZip.compress, _GZip.decompress, (_coconut_complex_partial(_coconut.operator.ge, {1: 27}, 2, ())))  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)

#: deflate :: Compression
#: -- (which is zlib's format)
deflate: Compression = Compression(  #45 (line in Coconut source)
    "deflate", _Zlib.compress, _Zlib.decompress, (_coconut_complex_partial(_coconut.operator.ge, {1: 13}, 2, ())))  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)


def compressionIsIdentity(compression: Compression) -> bool:  #50 (line in Coconut source)
    """
    compressionIsIdentity :: Compression -> Bool
    """  #53 (line in Coconut source)
    return compression.compressionId == noCompression.compressionId  #54 (line in Coconut source)


#: allSupportedCompression :: NonEmpty Compression
if not TYPE_CHECKING: _coconut_lazy_annotate_def(compressionIsIdentity)  #50 (line in Coconut source)


allSupportedCompression: _coconut.typing.Sequence[Compression] = (gzip, deflate, noCompression)  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


class Negotation(_coconut.NamedTuple("Negotation", [("offer", '_coconut.typing.Sequence[CompressionId]'), ("choose", '_coconut.typing.Callable[[_coconut.typing.Sequence[CompressionId]], Compression]'), ("supported", '_coconut.typing.Sequence[Compression]')])):  #61 (line in Coconut source)
    """
    data Negotation = Negotation {
        offer :: NonEmpty CompressionId,    -- what the other side may use
        choose :: NonEmpty CompressionId -> Compression,
            -- from what the other side can read
        supported :: [Compression]          -- what this side can read
    }
    -- (spelled as in Haskell)
    """  #74 (line in Coconut source)


    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('offer', 'choose', 'supported')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        offer: _coconut.typing.Sequence[CompressionId]  #61 (line in Coconut source)
        choose: _coconut.typing.Callable[[_coconut.typing.Sequence[CompressionId]], Compression]  #61 (line in Coconut source)
        supported: _coconut.typing.Sequence[Compression]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (offer, choose, supported,) = _coconut.data_field_getters(3)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('offer', 'choose', 'supported'))  #61 (line in Coconut source)

def getSupported(negotation: Negotation, name: CompressionId) -> _coconut.typing.Optional[Compression]:  #77 (line in Coconut source)
    """
    getSupported :: Negotation -> CompressionId -> Maybe Compression
    """  #80 (line in Coconut source)
    _coconut_where_found_0 = [c for c in negotation.supported if c.compressionId == name]  #82 (line in Coconut source)


    return _coconut_where_found_0[0] if _coconut_where_found_0 else None  #81 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSupported)  #77 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def chooseFirst(ours: _coconut.typing.Sequence[Compression]) -> Negotation:  #85 (line in Coconut source)
    """
    chooseFirst :: NonEmpty Compression -> Negotation
    -- the first of ours that the other side can read
    """  #89 (line in Coconut source)
    if ours:  #98 (line in Coconut source)
        return Negotation(  #91 (line in Coconut source)
                [c.compressionId for c in ours],  #92 (line in Coconut source)
                lambda theirs: (  #93 (line in Coconut source)
                    [c for c in ours if c.compressionId in theirs] + [noCompression,]  #94 (line in Coconut source)
                )[0],  #95 (line in Coconut source)
                ours)  #96 (line in Coconut source)
    return _coconut_tail_call_of(error)("chooseFirst: none to choose from")  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseFirst)  #85 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def only(compression: Compression) -> Negotation:  #103 (line in Coconut source)
    """
    only :: Compression -> Negotation
    -- that, or none
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(chooseFirst)((compression, noCompression))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(only)  #103 (line in Coconut source)


def insist(compression: Compression) -> Negotation:  #111 (line in Coconut source)
    """
    insist :: Compression -> Negotation
    -- also if the other side doesn't say that it can read it
    """  #115 (line in Coconut source)
    return Negotation([compression.compressionId,], lambda _: compression, (compression,))  #116 (line in Coconut source)


#: none :: Negotation
if not TYPE_CHECKING: _coconut_lazy_annotate_def(insist)  #111 (line in Coconut source)


none: Negotation = insist(noCompression)  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)

#: defaultNegotation :: Negotation
defaultNegotation: Negotation = chooseFirst(allSupportedCompression)  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


__all__ = [  #126 (line in Coconut source)
    "allSupportedCompression",  #127 (line in Coconut source)
    "chooseFirst",  #128 (line in Coconut source)
    "Compression",  #129 (line in Coconut source)
    "CompressionId",  #130 (line in Coconut source)
    "compressionIsIdentity",  #131 (line in Coconut source)
    "defaultNegotation",  #132 (line in Coconut source)
    "deflate",  #133 (line in Coconut source)
    "getSupported",  #134 (line in Coconut source)
    "gzip",  #135 (line in Coconut source)
    "insist",  #136 (line in Coconut source)
    "Negotation",  #137 (line in Coconut source)
    "noCompression",  #138 (line in Coconut source)
    "none",  #139 (line in Coconut source)
    "only"]  #140 (line in Coconut source)
