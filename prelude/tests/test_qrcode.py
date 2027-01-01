#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd88988df

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_qrcode.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Codec.QRCode. The digests are of the codes that Python's qrcode
package makes for the same data, version, error level, and mask.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



from hashlib import sha256  #6 (line in Coconut source)

from prelude.base.classes import mconcat  #8 (line in Coconut source)
from prelude.base.foldable import sequenceA  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Codec.QRCode import H  #11 (line in Coconut source)
from prelude.Codec.QRCode import Iso8859_1  #11 (line in Coconut source)
from prelude.Codec.QRCode import Iso8859_1OrUtf8WithECI  #11 (line in Coconut source)
from prelude.Codec.QRCode import Iso8859_1OrUtf8WithoutECI  #11 (line in Coconut source)
from prelude.Codec.QRCode import L  #11 (line in Coconut source)
from prelude.Codec.QRCode import M  #11 (line in Coconut source)
from prelude.Codec.QRCode import Mask3  #11 (line in Coconut source)
from prelude.Codec.QRCode import Mask5  #11 (line in Coconut source)
from prelude.Codec.QRCode import Q  #11 (line in Coconut source)
from prelude.Codec.QRCode import QRCodeOptions  #11 (line in Coconut source)
from prelude.Codec.QRCode import Utf8WithECI  #11 (line in Coconut source)
from prelude.Codec.QRCode import Utf8WithoutECI  #11 (line in Coconut source)
from prelude.Codec.QRCode import defaultQRCodeOptions  #11 (line in Coconut source)
from prelude.Codec.QRCode import encode  #11 (line in Coconut source)
from prelude.Codec.QRCode import encodeAlphanumeric  #11 (line in Coconut source)
from prelude.Codec.QRCode import encodeAutomatic  #11 (line in Coconut source)
from prelude.Codec.QRCode import encodeBinary  #11 (line in Coconut source)
from prelude.Codec.QRCode import encodeKanji  #11 (line in Coconut source)
from prelude.Codec.QRCode import encodeNumeric  #11 (line in Coconut source)
from prelude.Codec.QRCode import encodeText  #11 (line in Coconut source)
from prelude.Codec.QRCode import toList  #11 (line in Coconut source)
from prelude.Codec.QRCode import toMatrix  #11 (line in Coconut source)
from prelude.Codec.QRCode.Intermediate import alphanumeric  #30 (line in Coconut source)
from prelude.Codec.QRCode.Intermediate import automatic  #30 (line in Coconut source)
from prelude.Codec.QRCode.Intermediate import binary  #30 (line in Coconut source)
from prelude.Codec.QRCode.Intermediate import eci  #30 (line in Coconut source)
from prelude.Codec.QRCode.Intermediate import intermediate  #30 (line in Coconut source)
from prelude.Codec.QRCode.Intermediate import kanji  #30 (line in Coconut source)
from prelude.Codec.QRCode.Intermediate import mixed  #30 (line in Coconut source)
from prelude.Codec.QRCode.Intermediate import numeric  #30 (line in Coconut source)
from prelude.Codec.QRCode.Intermediate import text  #30 (line in Coconut source)
from prelude.Codec.QRCode.Intermediate import encode as encode_intermediate  #33 (line in Coconut source)
from prelude.Codec.QRCode.Intermediate.Special import emptyNumericSegment  #34 (line in Coconut source)
from prelude.Codec.QRCode.Internal import _MASKS  #35 (line in Coconut source)
from prelude.Codec.QRCode.JuicyPixels import toImage  #36 (line in Coconut source)
from prelude.Codec.QRCode.JuicyPixels import toPngDataUrlBS  #36 (line in Coconut source)
from prelude.Codec.QRCode.JuicyPixels import toPngDataUrlS  #36 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #37 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #38 (line in Coconut source)

SMALL = defaultQRCodeOptions(L())  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def fixed(version, level, mask):  #43 (line in Coconut source)
    return _coconut_tail_call_of(QRCodeOptions)(  #43 (line in Coconut source)
        version, version, level, False, Just(mask))  #44 (line in Coconut source)



def digest(image):  #48 (line in Coconut source)
    return sha256("".join(toList("1", "0", fromJust(image))).encode()).hexdigest()[:16]  #49 (line in Coconut source)



@_coconut_tco  #52 (line in Coconut source)
def bits(segment, versions=0):  #52 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(fromJust(segment).unQRSegment(versions))  #52 (line in Coconut source)



def test_a_small_code():  #55 (line in Coconut source)
    image = fromJust(encodeAlphanumeric(fixed(1, M(), Mask3()), "HELLO WORLD"))  #56 (line in Coconut source)
    assert (image.qrVersion, image.qrErrorLevel, image.qrImageSize) == (1, M(), 21)  #57 (line in Coconut source)
    rows = ["".join(row) for row in toMatrix("#", ".", image)]  #58 (line in Coconut source)
    assert [row[:7] for row in rows[:7]] == [  #59 (line in Coconut source)
        "#######", "#.....#", "#.###.#", "#.###.#", "#.###.#", "#.....#", "#######"]  #60 (line in Coconut source)
    assert digest(Just(image)) == "242c59e836a019a7"  #62 (line in Coconut source)



def test_the_same_as_others_make():  #65 (line in Coconut source)
    numbers = "".join([str(i * i) for i in range(200)])  #66 (line in Coconut source)
    assert [  #67 (line in Coconut source)
        digest(encodeBinary(fixed(7, Q(), Mask5()), bytes(range(80)))),  #68 (line in Coconut source)
        digest(encodeNumeric(fixed(15, H(), Mask3()), numbers[:400])),  #69 (line in Coconut source)
        digest(encodeText(fixed(32, L(), Mask5()), Iso8859_1(), "é" * 1500)),  #70 (line in Coconut source)
        digest(encodeBinary(fixed(40, H(), Mask3()), bytes(range(256)) * 4))  #71 (line in Coconut source)
        ] == ["78fc1a40c37f6f90", "0bbc69250b1e069e", "5e758811d7ec69bb", "ab629f93d2d6eeb8"]  #72 (line in Coconut source)



def test_segments():  #75 (line in Coconut source)
    # (the standard's examples)
    assert (  #77 (line in Coconut source)
        bits(numeric("01234567"))  #78 (line in Coconut source)
        == "0001" + "0000001000" + "0000001100" + "0101011001" + "1000011")  #79 (line in Coconut source)
    assert bits(numeric([0, 1, 2])) == bits(numeric("012"))  #81 (line in Coconut source)
    assert (  #82 (line in Coconut source)
        bits(alphanumeric("AC-42"))  #83 (line in Coconut source)
        == "0010" + "000000101" + "00111001110" + "11100111001" + "000010")  #84 (line in Coconut source)
    assert bits(kanji("点茗")) == "1000" + "00000010" + "0110110011111" + "1101010101010"  #86 (line in Coconut source)
    assert bits(Just(binary(b"a"))) == "0100" + "00000001" + "01100001"  #87 (line in Coconut source)
    assert bits(Just(binary(b"a")), 1) == "0100" + "0000000000000001" + "01100001"  #88 (line in Coconut source)
    assert [bits(eci(n)) for n in [26, 1000, 999999]] == [  #89 (line in Coconut source)
        "0111" + "00011010",  #90 (line in Coconut source)
        "0111" + "10" + "00001111101000",  #91 (line in Coconut source)
        "0111" + "110" + "011110100001000111111"]  #92 (line in Coconut source)
    assert eci(-1) == nothing == eci(1000000)  #94 (line in Coconut source)



def test_what_cannot_be_encoded():  #97 (line in Coconut source)
    assert numeric("12a") == nothing == numeric([10,])  #98 (line in Coconut source)
    assert alphanumeric("abc") == nothing  #99 (line in Coconut source)
    assert alphanumeric(mk("abc")).__fmap__(((lambda _coconut_obj: _coconut_obj.unQRSegment(0)) if TYPE_CHECKING else _coconut.operator.methodcaller("unQRSegment", 0))) == alphanumeric("ABC").__fmap__(  #100 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.unQRSegment(0)) if TYPE_CHECKING else _coconut.operator.methodcaller("unQRSegment", 0)))  #101 (line in Coconut source)
    assert kanji("abc") == nothing == kanji("ｱ")  #103 (line in Coconut source)
    assert text(Iso8859_1(), "€") == nothing  #104 (line in Coconut source)
    assert mixed(Iso8859_1(), "a€") == nothing  #105 (line in Coconut source)
    assert encodeKanji(SMALL, "漢字").__fmap__(((lambda _coconut_obj: _coconut_obj.qrVersion) if TYPE_CHECKING else _coconut.operator.attrgetter("qrVersion"))) == Just(1)  #106 (line in Coconut source)



def test_encodings():  #109 (line in Coconut source)
    latin = Just(binary("é".encode("latin-1")).unQRSegment(0))  #110 (line in Coconut source)
    utf8 = Just(binary("é".encode("utf-8")).unQRSegment(0))  #111 (line in Coconut source)
    encoded = [  #112 (line in Coconut source)
        text(e, "é").__fmap__(((lambda _coconut_obj: _coconut_obj.unQRSegment(0)) if TYPE_CHECKING else _coconut.operator.methodcaller("unQRSegment", 0)))  #113 (line in Coconut source)
        for e in [  #114 (line in Coconut source)
            Iso8859_1(),  #115 (line in Coconut source)
            Utf8WithoutECI(),  #116 (line in Coconut source)
            Iso8859_1OrUtf8WithoutECI(),  #117 (line in Coconut source)
            Iso8859_1OrUtf8WithECI()]]  #118 (line in Coconut source)
    assert encoded == [latin, utf8, latin, latin]  #121 (line in Coconut source)
    marked = "0111" + "00011010"  #122 (line in Coconut source)
    assert bits(text(Utf8WithECI(), "é")) == marked + bits(text(Utf8WithoutECI(), "é"))  #123 (line in Coconut source)
    assert bits(text(Iso8859_1OrUtf8WithECI(), "€")) == marked + bits(  #124 (line in Coconut source)
        text(Utf8WithoutECI(), "€"))  #125 (line in Coconut source)



def test_automatic():  #129 (line in Coconut source)
    te = Utf8WithoutECI()  #130 (line in Coconut source)
    assert bits(automatic(te, "123")) == bits(numeric("123"))  #131 (line in Coconut source)
    assert bits(automatic(te, "A123")) == bits(alphanumeric("A123"))  #132 (line in Coconut source)
    assert bits(automatic(te, "漢字")) == bits(kanji("漢字"))  #133 (line in Coconut source)
    assert bits(automatic(te, "a123")) == bits(text(te, "a123"))  #134 (line in Coconut source)
    assert encodeAutomatic(SMALL, te, "") == nothing  #135 (line in Coconut source)



def test_mixed():  #138 (line in Coconut source)
    te = Utf8WithoutECI()  #139 (line in Coconut source)
    # a few digits aren't worth a segment of their own, but many are:
    assert bits(mixed(te, "ab12")) == bits(text(te, "ab12"))  #141 (line in Coconut source)
    many = "abc" + "1" * 30  #142 (line in Coconut source)
    assert bits(mixed(te, many)) == bits(text(te, "abc")) + bits(numeric("1" * 30))  #143 (line in Coconut source)
    url = "https://example.com/"  #144 (line in Coconut source)
    assert bits(mixed(te, url + "9" * 40 + "/x")) == (  #145 (line in Coconut source)
        bits(text(te, url)) + bits(numeric("9" * 40)) + bits(text(te, "/x")))  #146 (line in Coconut source)
    assert bits(mixed(Iso8859_1(), "漢字漢字")) == bits(kanji("漢字漢字"))  #148 (line in Coconut source)
    assert bits(mixed(te, mk("hello world"))) == bits(alphanumeric("HELLO WORLD"))  #149 (line in Coconut source)
    assert bits(mixed(te, "")) == ""  #150 (line in Coconut source)



def test_mixed_is_never_longer():  #153 (line in Coconut source)
    texts = [  #154 (line in Coconut source)
        "HELLO 12345678 world 漢字かな 0000000000",  #155 (line in Coconut source)
        "AB12ab" * 9,  #156 (line in Coconut source)
        "漢a字1" * 7,  #157 (line in Coconut source)
        "1a" * 20 + "ABCDEFGHIJK" * 3 + "7" * 15]  #158 (line in Coconut source)
    te = Utf8WithoutECI()  #160 (line in Coconut source)
    assert all(  #161 (line in Coconut source)
        (len(bits(mixed(te, s), v)) <= len(bits(automatic(te, s), v))  #162 (line in Coconut source)
        for s in texts  #163 (line in Coconut source)
        for v in range(3)))  #164 (line in Coconut source)



def test_versions_and_error_levels():  #168 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def chosen(options, n):  #169 (line in Coconut source)
        return _coconut_tail_call_of(encodeNumeric(options, "1" * n).__fmap__)(lambda i: (i.qrVersion, i.qrErrorLevel))  #170 (line in Coconut source)

    # (as many digits as the standard says that there's room for)

    assert [chosen(SMALL, n) for n in [17, 18, 41, 42, 7089, 7090]] == [  #173 (line in Coconut source)
        Just((1, H())),  #174 (line in Coconut source)
        Just((1, Q())),  #175 (line in Coconut source)
        Just((1, L())),  #176 (line in Coconut source)
        Just((2, Q())),  #177 (line in Coconut source)
        Just((40, L())),  #178 (line in Coconut source)
        nothing]  #179 (line in Coconut source)
    plain = SMALL._replace(qroBoostErrorLevel=False)  #181 (line in Coconut source)
    assert [chosen(plain, n) for n in [17, 42]] == [Just((1, L())), Just((2, L()))]  #182 (line in Coconut source)
    assert chosen(SMALL._replace(qroMinVersion=5, qroMaxVersion=6), 1) == Just((5, H()))  #183 (line in Coconut source)
    assert chosen(SMALL._replace(qroMaxVersion=1), 42) == nothing  #184 (line in Coconut source)
    assert chosen(defaultQRCodeOptions(H()), 3057) == Just((40, H()))  #185 (line in Coconut source)
    assert chosen(defaultQRCodeOptions(H()), 3058) == nothing  #186 (line in Coconut source)



def test_intermediate():  #189 (line in Coconut source)
    parts = [alphanumeric("HTTPS://EXAMPLE.COM/"), numeric("0123456789")]  #190 (line in Coconut source)
    whole = sequenceA(parts).__fmap__(mconcat)  #191 (line in Coconut source)
    qr = fromJust(whole.__bind__(_coconut_partial(intermediate, defaultQRCodeOptions(M()))))  #192 (line in Coconut source)
    assert (qr.qrIntermediateVersion, qr.qrIntermediateErrorLevel) == (2, Q())  #193 (line in Coconut source)
    assert qr.qrIntermediateDataSize == sum((len(bits(part)) for part in parts))  #194 (line in Coconut source)
    assert encode_intermediate(qr).qrImageSize == 25  #195 (line in Coconut source)
    assert bits(Just(emptyNumericSegment)) == "0001" + "0" * 10  #196 (line in Coconut source)
    assert (  #197 (line in Coconut source)
        mconcat([binary(b"a"), binary(b"")]).unQRSegment(0)  #198 (line in Coconut source)
        == binary(b"a").unQRSegment(0))  #199 (line in Coconut source)



def test_the_best_mask_is_chosen():  #203 (line in Coconut source)
    image = fromJust(encode(SMALL, Utf8WithoutECI(), "https://www.haskell.org"))  #204 (line in Coconut source)
    each = [  #205 (line in Coconut source)
        encode(  #206 (line in Coconut source)
            SMALL._replace(qroMask=Just(mask)),  #207 (line in Coconut source)
            Utf8WithoutECI(),  #208 (line in Coconut source)
            "https://www.haskell.org")  #209 (line in Coconut source)
        for mask in [Mask3(), Mask5()]]  #211 (line in Coconut source)
    assert len(_MASKS) == 8 and each[0] != each[1]  #213 (line in Coconut source)
    assert image == fromJust(encode(SMALL, Utf8WithoutECI(), "https://www.haskell.org"))  #214 (line in Coconut source)



def test_images():  #217 (line in Coconut source)
    qr = fromJust(encodeNumeric(SMALL, "123"))  #218 (line in Coconut source)
    assert toImage(0, 1, qr).imageData == bytes(toList(0, 255, qr))  #219 (line in Coconut source)
    large = toImage(4, 3, qr)  #220 (line in Coconut source)
    assert (large.imageWidth, large.imageHeight) == (87, 87)  #221 (line in Coconut source)
    assert large.imageData[:87 * 12] == b"\xff" * (87 * 12)  #222 (line in Coconut source)
    assert large.imageData[87 * 12:][:87] == large.imageData[87 * 14:][:87]  #223 (line in Coconut source)
    assert large.imageData[87 * 12:][:36] == b"\xff" * 12 + b"\0" * 21 + b"\xff" * 3  #224 (line in Coconut source)
    url = toPngDataUrlS(4, 3, qr)  #225 (line in Coconut source)
    assert url.startswith("data:image/png;base64,") and url.encode() == toPngDataUrlBS(  #226 (line in Coconut source)
        4, 3, qr)  #227 (line in Coconut source)
