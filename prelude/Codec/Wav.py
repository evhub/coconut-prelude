#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6d3a67ec

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Codec/Wav.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Wav (the HCodecs package): reading and writing WAVE files.

    exportFile("a.wav", Audio(44100, 1, convert(Int16, samples)))
    importFile(Int16, "a.wav")

The type that samples should have comes first (Word8, Int16, Int32, and
Int64 can be written).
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



import array as _array  #11 (line in Coconut source)
import sys as _sys  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #16 (line in Coconut source)
from prelude.base.types import Either  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.Data.Audio import Audio  #18 (line in Coconut source)
from prelude.Data.Audio import SampleData  #18 (line in Coconut source)
from prelude.Data.Audio import convert  #18 (line in Coconut source)
from prelude.Data.Audio import sampleNumber  #18 (line in Coconut source)
from prelude.Data.Audio import sampleType  #18 (line in Coconut source)
from prelude.Data.ByteString import readFile  #19 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #19 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #20 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #20 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #20 (line in Coconut source)
from prelude.Data.ByteString.Builder import word16LE  #20 (line in Coconut source)
from prelude.Data.ByteString.Builder import word32LE  #20 (line in Coconut source)


class _Invalid(ValueError):  #29 (line in Coconut source)
    """What's wrong with some bytes."""  #30 (line in Coconut source)


def _little(samples: SampleData) -> SampleData:  #33 (line in Coconut source)
    """The samples with their bytes the other way around, if that isn't the machine's."""  #34 (line in Coconut source)
    if _sys.byteorder == "little":  #35 (line in Coconut source)
        return samples  #36 (line in Coconut source)
    swapped = samples[:]  #37 (line in Coconut source)
    swapped.byteswap()  #38 (line in Coconut source)
    return swapped  #39 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_little)  #33 (line in Coconut source)


def bitsPerSample(kind: T.Any) -> int:  #45 (line in Coconut source)
    """
    bitsPerSample :: AudibleInWav a => a -> Int
    -- of a type
    """  #49 (line in Coconut source)
    return _array.array(convert(kind, _array.array("d")).typecode).itemsize * 8  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitsPerSample)  #45 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def buildWav(audio: Audio) -> Builder:  #53 (line in Coconut source)
    """
    buildWav :: AudibleInWav a => Audio a -> Builder
    """  #56 (line in Coconut source)
    rate, channels, samples = audio  #57 (line in Coconut source)
    if samples.typecode not in "Bhiq":  #58 (line in Coconut source)
        raise ValueError(  #59 (line in Coconut source)
            f"a WAVE file can't have samples of the type {sampleType(samples).__name__}")  #60 (line in Coconut source)
    size = samples.itemsize  #62 (line in Coconut source)
    length = sampleNumber(samples) * size  #63 (line in Coconut source)
    padding = length % 2  #64 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #65 (line in Coconut source)
        byteString(b"RIFF"), word32LE(36 + length + padding)), byteString(b"WAVEfmt ")),  #66 (line in Coconut source)
        word32LE(16)), word16LE(1)), word16LE(channels)), word32LE(  #67 (line in Coconut source)
            rate)),  #68 (line in Coconut source)
        word32LE(rate * channels * size)),  #69 (line in Coconut source)
        word16LE(channels * size)), word16LE(8 * size)),  #70 (line in Coconut source)
        byteString(b"data")), word32LE(length)), byteString(_little(samples).tobytes())), byteString(  #71 (line in Coconut source)
            bytes(padding)))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildWav)  #53 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def exportFile(path: str, audio: Audio) -> IO[Unit]:  #77 (line in Coconut source)
    """
    exportFile :: AudibleInWav a => FilePath -> Audio a -> IO ()
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: toLazyByteString(buildWav(audio))).__bind__)(_coconut_partial(writeFile, path))  #81 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exportFile)  #77 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _u(data: bytes) -> int:  #87 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(data, "little")  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_u)  #87 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _chunks(data: bytes) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[bytes, bytes])]:  #90 (line in Coconut source)
    """The names and contents of a file's parts, which start at even places."""  #91 (line in Coconut source)

    def step(at: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[bytes, bytes]), int])]:  #93 (line in Coconut source)
        if at + 8 > len(data):  #94 (line in Coconut source)
            return None  #95 (line in Coconut source)
        size = _u(data[at + 4:at + 8])  #96 (line in Coconut source)
        return (  #97 (line in Coconut source)
            (data[at:at + 4], data[at + 8:at + 8 + size]), at + 8 + size + size % 2)  #98 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "bytes": lambda: bytes})  #93 (line in Coconut source)


    return _coconut_tail_call_of(unfold)(step, 12)  #101 (line in Coconut source)


#: the kinds of samples that there can be: whether they're floats, and how many bits they have
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunks)  #90 (line in Coconut source)


_codes: T.Dict[(_coconut.typing.Tuple[bool, int]), str] = {  #105 (line in Coconut source)
    (False, 8): "B",  #106 (line in Coconut source)
    (False, 16): "h",  #107 (line in Coconut source)
    (False, 32): "i",  #108 (line in Coconut source)
    (False, 64): "q",  #109 (line in Coconut source)
    (True, 32): "f",  #110 (line in Coconut source)
    (True, 64): "d"}  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def _samples(floating: bool, bits: int, data: bytes) -> SampleData:  #115 (line in Coconut source)

        if _coconut.isinstance(floating, _coconut.bool) and floating is False and bits == 24:  #117 (line in Coconut source)
            # each with a byte of zeros, as numbers of 32 bits
            wide = bytearray(len(data) // 3 * 4)  #119 (line in Coconut source)
            consume((wide.__setitem__(slice(i + 1, None, 4), data[i::3]) for i in range(3)))  #120 (line in Coconut source)
            return _little(_array.array("i", bytes(wide)))  #121 (line in Coconut source)
        if (floating, bits) in _codes:  #122 (line in Coconut source)
            return _little(  #122 (line in Coconut source)
                _array.array(_codes[(floating, bits)], data))  #123 (line in Coconut source)
        raise _Invalid(f"{bits} bitsPerSample is not supported")  #126 (line in Coconut source)


else:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    @_coconut_match_params('0 floating, bits, data', {"floating": 'bool', "bits": 'int', "data": 'bytes', "return": 'SampleData'})  #115 (line in Coconut source)
    def _samples(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #115 (line in Coconut source)
        if not _coconut_match_check_0:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("data" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                if (_coconut_match_args[0] is False) and (_coconut_match_args[1] == 24):  #117 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data")  #117 (line in Coconut source)
                    _coconut_match_set_name_data = _coconut_match_temp_0  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)
                data = _coconut_match_set_name_data  #117 (line in Coconut source)

                wide = bytearray(len(data) // 3 * 4)  #119 (line in Coconut source)
                consume((wide.__setitem__(slice(i + 1, None, 4), data[i::3]) for i in range(3)))  #120 (line in Coconut source)
                return _coconut_tail_call_of(_little)(_array.array("i", bytes(wide)))  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("floating" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bits" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("data" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("floating")  #122 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bits")  #122 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data")  #122 (line in Coconut source)
                _coconut_match_set_name_floating = _coconut_match_temp_1  #122 (line in Coconut source)
                _coconut_match_set_name_bits = _coconut_match_temp_2  #122 (line in Coconut source)
                _coconut_match_set_name_data = _coconut_match_temp_3  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                floating = _coconut_match_set_name_floating  #122 (line in Coconut source)
                bits = _coconut_match_set_name_bits  #122 (line in Coconut source)
                data = _coconut_match_set_name_data  #122 (line in Coconut source)
                if (floating, bits) in _codes:  #122 (line in Coconut source)

                    return _coconut_tail_call_of(_little)(  #122 (line in Coconut source)
                        _array.array(_codes[(floating, bits)], data))  #123 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_0 = False  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("bits" not in _coconut_match_kwargs):  #125 (line in Coconut source)
                _coconut_match_set_name_bits = _coconut_match_args[1]  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                bits = _coconut_match_set_name_bits  #125 (line in Coconut source)

                raise _Invalid(f"{bits} bitsPerSample is not supported")  #126 (line in Coconut source)



        if _coconut_match_check_0 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _samples', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)




@_coconut_tco  #129 (line in Coconut source)
def _parsed(kind: T.Any, data: bytes) -> Audio:  #129 (line in Coconut source)
    if data[:4] != b"RIFF" or data[8:12] != b"WAVE":  #130 (line in Coconut source)
        raise _Invalid("it isn't a WAVE file")  #131 (line in Coconut source)
    chunks = dict(_chunks(data))  #132 (line in Coconut source)
    if b"fmt " not in chunks or b"data" not in chunks or len(chunks[b"fmt "]) < 16:  #133 (line in Coconut source)
        raise _Invalid("it has no format, or no data")  #134 (line in Coconut source)
    format_, samples = chunks[b"fmt "], chunks[b"data"]  #135 (line in Coconut source)
    # (longer formats say what the samples are later)
    code = (  #137 (line in Coconut source)
        _u(format_[24:26])  #138 (line in Coconut source)
        if _u(format_[:2]) == 0xfffe and len(format_) >= 26  #139 (line in Coconut source)
        else _u(format_[:2]))  #140 (line in Coconut source)
    if code not in (1, 3):  #142 (line in Coconut source)
        raise _Invalid(f"its compression ({code}) is not supported")  #143 (line in Coconut source)
    channels, rate, slice_, bits = (  #144 (line in Coconut source)
        _u(format_[2:4]), _u(format_[4:8]), _u(format_[12:14]), _u(format_[14:16]))  #145 (line in Coconut source)
    if not channels or slice_ != bits // 8 * channels:  #147 (line in Coconut source)
        raise _Invalid("bytesPerSampleSlice /= (div bitsPerSample 8) * channelNumber")  #148 (line in Coconut source)
    whole = samples[:len(samples) // slice_ * slice_]  #149 (line in Coconut source)
    return _coconut_tail_call_of(Audio)(rate, channels, convert(kind, _samples(code == 3, bits, whole)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #129 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def parseWav(kind: T.Any, data: bytes) -> Either[str, Audio]:  #153 (line in Coconut source)
    """
    parseWav :: AudibleInWav a => ByteString -> Either String (Audio a)
    """  #156 (line in Coconut source)
    try:  #157 (line in Coconut source)
        return Right(_parsed(kind, data))  #158 (line in Coconut source)
    except _Invalid as err:  #159 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseWav)  #153 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def importFile(kind: T.Any, path: str) -> IO[Either[str, Audio]]:  #163 (line in Coconut source)
    """
    importFile :: AudibleInWav a => FilePath -> IO (Either String (Audio a))
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(readFile(path).__fmap__)(_coconut_partial(parseWav, kind))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(importFile)  #163 (line in Coconut source)


__all__ = [  #170 (line in Coconut source)
    "bitsPerSample",  #171 (line in Coconut source)
    "buildWav",  #172 (line in Coconut source)
    "exportFile",  #173 (line in Coconut source)
    "parseWav",  #174 (line in Coconut source)
    "importFile"]  #175 (line in Coconut source)
